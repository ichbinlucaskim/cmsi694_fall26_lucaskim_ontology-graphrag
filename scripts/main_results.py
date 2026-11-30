"""Write docs/results/main-results.md from committed result files (SCRUM-23).

    python scripts/main_results.py
    python scripts/main_results.py --questions /abs/path/data/processed/2wiki_subset/questions_50.jsonl \\
        --graph "baseline=runs/baseline/study50" --graph "ontology v2=runs/ontology-v2/study50" --overwrite

Inputs, all under docs/results/ unless overridden:

    baseline-study50-scores.json                 A scores (copy of the run's scores.json)
    ontology-v2-study50-scores.json              B scores
    paired-ontology-v2-vs-baseline-study50.json  scripts/compare_paired.py output
    baseline-study50-manifest.json               A run manifest
    ontology-v2-study50-manifest.json            B run manifest (index and query); when
                                                 missing, ontology-v2-study50-index-manifest.json
                                                 gives the index part only
    graph-metrics-study50.md                     scripts/graph_metrics.py report
    duplicate-sample-smoke10.md                  hand-checked duplicate precision
    failure-notes-study50.json                   optional hand-written failure reasons

plus the frozen study50 questions (--questions, default
data/processed/2wiki_subset/questions_50.jsonl; its sha256 must equal the one
in data/subsets/manifest.json), and the official aliases (--aliases, default
data/raw/2wiki/id_aliases.json), used only to score the raw and normalized
answers of rows the answer-normalization fallback changed. Every number in the output is read from one of
these files. A part whose input is missing is written as a line starting with
"PENDING", and the script prints how many there are; --require-complete makes
any PENDING an error. An existing output is refused unless --overwrite.

Failure cases. For each question type, in subset order, the questions that
not both conditions answered right (EM with aliases) are candidates;
questions on which the conditions disagree come first, then questions both
got wrong, and the first two are taken. Any question with a gold paragraph
that failed in either index is added. Without B scores the selection uses A
alone and is marked provisional.

Likely reason, per wrong answer, first rule that applies:
1. failure-notes-study50.json gives one for the question and condition.
2. A gold paragraph failed in that condition's index: "retrieval (gold
   paragraph failed in the index)".
3. Retrieval recall below 1: "retrieval (gold paragraph not retrieved)".
4. With --graph for that condition and a gold answer that is not yes or no:
   if no graph entity name equals the gold answer after the official
   normalize_answer, "extraction (answer entity not in the graph)"; else
   "answer generation (gold retrieved, answer entity in the graph)".
5. Otherwise PENDING, to be decided by hand in failure-notes-study50.json.

Standard library only.
"""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

import freeze_subset
import relation_conformance as rcf
import score

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs" / "results"
A_LABEL, B_LABEL = "baseline", "ontology v2"
SUBSET, QUESTIONS_FILE = "study50", "questions_50.jsonl"
PENDING = "PENDING"
CASES_PER_TYPE = 2
METRIC_LABELS = {"em": "EM", "em_alias": "EM (aliases)", "f1": "F1", "f1_alias": "F1 (aliases)",
                 "retrieval_recall": "Retrieval recall"}
# Recorded by hand after the study50 query (SCRUM-22); not derived from the inputs.
FALLBACK_KNOWN_BUG = (
    "**Known bug in the fallback rule.** The rule keeps the first sentence and ends a sentence at a "
    "period, whitespace and a capital letter, so an abbreviation such as Mr., St. or Dr. is read as a "
    "sentence end: the ontology v2 answer \"Mr. Ace\" (question 44) was cut to \"Mr\". "
    "`normalize_answer` was not changed for this study, so the scores above use the rule as it ran."
)
FOLLOW_UP = [
    "Fix the abbreviation bug in `normalize_answer` (`scripts/run_condition.py`), then re-normalize "
    "both study50 runs with `python scripts/run_condition.py renormalize` (no model calls) and "
    "re-score them.",
]
STRUCTURE_ROWS = [
    "Entities",
    "Relations",
    "Entity-type conformance",
    "Relation conformance",
    "Relations with comma-joined keywords",
    "Date relations, by label",
    "Date relations, edges with a date-named entity at either end",
    "Entities named as a relation label",
    "Duplicate rate",
]


# ------------------------------------------------------------------ inputs


def read_json(path: Path) -> dict | None:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def shown(path: Path) -> str:
    path = path.resolve()
    return str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)


def markdown_table(text: str, heading: str) -> dict[str, list[str]]:
    """Rows of the first table after a '## heading' line, keyed by first cell; header under ''."""
    marker = f"## {heading}\n"
    lines = text.split(marker, 1)[1].splitlines() if marker in text else []
    rows: dict[str, list[str]] = {}
    for line in lines:
        if not line.startswith("|"):
            if rows:
                break
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if set(cells[0]) <= {"-"} and cells[0]:
            continue
        rows.setdefault(cells[0] if rows else "", cells[1:])
    return rows


def load_questions(path: Path) -> dict[str, dict] | None:
    """Frozen questions keyed by _id, after checking the file's sha256 against the subset manifest."""
    if not path.exists():
        return None
    manifest = json.loads(freeze_subset.MANIFEST_PATH.read_text(encoding="utf-8"))
    expected = manifest["subsets"][SUBSET]["files"][QUESTIONS_FILE]
    if freeze_subset.sha256_of(path) != expected:
        raise SystemExit(f"{path} does not match the sha256 in {shown(freeze_subset.MANIFEST_PATH)}")
    with path.open(encoding="utf-8") as f:
        return {q["_id"]: q for q in map(json.loads, f)}


def graph_entities(run_dir: Path) -> set[str]:
    nodes, _ = rcf.read_graph(run_dir / "lightrag" / rcf.GRAPH_FILE)
    return {score.normalize_answer(n.get("entity_id") or "") for n in nodes}


# --------------------------------------------------------------- manifests


def index_summary(manifest: dict | None) -> dict | None:
    if not manifest or not manifest.get("index"):
        return None
    sessions = manifest["index"]
    completed = [r for r in sessions if r.get("status") == "completed"]
    if not completed:
        return None
    last = completed[-1]
    walls = [r["indexing_wall_s"] if "indexing_wall_s" in r else _elapsed(r) for r in sessions]
    with_tokens = [r for r in sessions if r.get("tokens")]
    return {
        "sessions": len(sessions),
        "wall_s": sum(walls),
        "paragraphs": manifest["paragraph_count"],
        "completed_wall_s": last["indexing_wall_s"],
        "completed_paragraphs": last["documents_processed_this_run"],
        "completed_s_per_paragraph": last["seconds_per_processed_document"],
        "llm_prompt": sum(r["tokens"]["llm"]["prompt_tokens"] for r in with_tokens),
        "llm_completion": sum(r["tokens"]["llm"]["completion_tokens"] for r in with_tokens),
        "llm_calls": sum(r["tokens"]["llm"]["call_count"] for r in with_tokens),
        "embedding_tokens": sum(r["tokens"]["embedding"]["prompt_tokens"] for r in with_tokens),
        "sessions_without_tokens": len(sessions) - len(with_tokens),
        "processed": last["status_counts"].get("processed", 0),
        "failed_ids": last.get("failed_ids", []),
        "commit": last["git"]["commit"],
        "dirty": last["git"]["dirty"],
        "model": last["models"]["llm"],
        "config_sha256": last["config_sha256"],
    }


def _elapsed(record: dict) -> float:
    return (datetime.fromisoformat(record["ended_at"]) - datetime.fromisoformat(record["started_at"])).total_seconds()


def query_summary(manifest: dict | None) -> dict | None:
    """Completed untagged query sessions; tagged sessions are repeats (SCRUM-35)."""
    if not manifest:
        return None
    runs = [r for r in manifest.get("query", []) if r.get("status") == "completed"]
    main = [r for r in runs if r.get("results_tag") is None]
    if not main:
        return None
    answered = sum(r["questions_answered"] for r in main)
    wall = sum(r["query_wall_s"] for r in main)
    last = main[-1]
    return {
        "sessions": len(main),
        "wall_s": wall,
        "answered": answered,
        "mean_s": wall / answered,
        "llm_prompt": sum(r["tokens"]["llm"]["prompt_tokens"] for r in main),
        "llm_completion": sum(r["tokens"]["llm"]["completion_tokens"] for r in main),
        "llm_calls": sum(r["tokens"]["llm"]["call_count"] for r in main),
        "repeat_tags": sorted({r["results_tag"] for r in runs if r.get("results_tag")}),
        "commit": last["git"]["commit"],
        "dirty": last["git"]["dirty"],
        "llm_cache": last["llm_cache"],
        "seed": last["seed"],
        "config_sha256": last["config_sha256"],
        "fallback_rows": last["normalization_fallback"]["rows_changed"],
        "fallback_changed": last["normalization_fallback"]["changed"],
        "index_incomplete": last.get("index_incomplete"),
    }


# ----------------------------------------------------------------- format


def pct(v: float) -> str:
    return f"{100 * v:.1f}"


def signed(v: float) -> str:
    return f"{100 * v:+.1f}" if v else "0.0"


def cell(agg: dict, metric: str) -> str:
    m = agg[metric]
    return f"{pct(m['mean'])} [{pct(m['ci95'][0])}, {pct(m['ci95'][1])}]"


def diff_cell(d: dict) -> str:
    return f"{signed(d['mean'])} [{signed(d['ci95'][0])}, {signed(d['ci95'][1])}]"


def p_value(p: float) -> str:
    return "1" if p == 1 else f"{p:.4f}" if p >= 0.0001 else f"{p:.1e}"


def esc(text) -> str:
    return str(text).replace("|", "\\|")


def pending(what: str) -> str:
    return f"{PENDING}: {what}."


# --------------------------------------------------------------- sections


def main_table(a: dict, b: dict | None, paired: dict | None, src: dict) -> list[str]:
    metrics = score.METRICS
    lines = [
        "## Main results",
        "",
        f"Percentages on the {a['overall']['n']} study50 questions, with the bootstrap 95% intervals "
        f"from `scripts/score.py` ({score.BOOTSTRAP_RESAMPLES:,} resamples, seed {score.BOOTSTRAP_SEED}). "
        "EM and F1 compare with the gold answer only; the alias columns are the official "
        "2WikiMultiHopQA v1.1 scores. The paired rows give ontology v2 minus baseline, in percentage "
        "points, with a bootstrap 95% interval over questions (`scripts/compare_paired.py`).",
        "",
        f"Sources: `{src['a_scores']}`, `{src['b_scores']}`, `{src['paired']}`.",
        "",
        "| Group | n | Condition | " + " | ".join(METRIC_LABELS[m] for m in metrics) + " |",
        "|---|---|---|" + "---|" * len(metrics),
    ]
    for name, agg in [("overall", a["overall"])] + list(a["by_type"].items()):
        lines.append(f"| {name} | {agg['n']} | {A_LABEL} | " + " | ".join(cell(agg, m) for m in metrics) + " |")
        bagg = b["overall"] if b and name == "overall" else (b["by_type"].get(name) if b else None)
        lines.append(f"| {name} | {agg['n']} | {B_LABEL} | " + " | ".join(
            cell(bagg, m) if bagg else PENDING for m in metrics) + " |")
        g = paired["groups"].get(name) if paired else None
        lines.append(f"| {name} | {agg['n']} | paired difference | " + " | ".join(
            diff_cell(g["difference"][m]) if g else PENDING for m in metrics) + " |")
    lines += [
        "",
        "### Paired outcomes",
        "",
        "Per question, right means a score of 1. The McNemar test is exact and two-sided, on the "
        "questions where exactly one condition is right.",
        "",
    ]
    if not paired:
        lines += [pending(f"run scripts/compare_paired.py to write `{src['paired']}`"), ""]
        return lines
    lines += [
        f"| Group | n | Right by | Both right | {A_LABEL} only | {B_LABEL} only | Both wrong | McNemar exact p |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for name, g in paired["groups"].items():
        for m in ("em", "em_alias"):
            o = g["outcomes"][m]
            lines.append(f"| {name} | {g['n']} | {METRIC_LABELS[m]} | {o['both_right']} | {o['a_only']} | "
                         f"{o['b_only']} | {o['both_wrong']} | {p_value(o['mcnemar_p'])} |")
    if paired.get("groups_excluding"):
        g = paired["groups_excluding"]["overall"]
        o, d = g["outcomes"]["em_alias"], g["difference"]["em_alias"]
        lines += [
            "",
            "Without " + ", ".join(f"`{q}`" for q in paired["excluded"]) + f" (n = {g['n']}): EM with "
            f"aliases, both right {o['both_right']}, {A_LABEL} only {o['a_only']}, {B_LABEL} only "
            f"{o['b_only']}, both wrong {o['both_wrong']}, McNemar p {p_value(o['mcnemar_p'])}; "
            f"difference {diff_cell(d)}.",
        ]
    lines += ["", *reading(paired), ""]
    return lines


def reading(paired: dict) -> list[str]:
    """What the overall paired result does and does not support, from its numbers alone."""
    g = paired["groups"]["overall"]
    o, d = g["outcomes"]["em_alias"], g["difference"]["em_alias"]
    lo, hi = d["ci95"]
    covers_zero = lo <= 0 <= hi
    text = (f"Overall, the conditions disagree on {o['a_only'] + o['b_only']} of {g['n']} questions "
            f"({o['a_only']} {A_LABEL} only, {o['b_only']} {B_LABEL} only). The EM-with-aliases difference "
            f"is {diff_cell(d)} percentage points and the exact McNemar p is {p_value(o['mcnemar_p'])}. ")
    if covers_zero or o["mcnemar_p"] >= 0.05:
        text += ("These numbers do not show that either condition answers better on this subset; a "
                 "difference of the observed size is within what one run on 50 questions can produce.")
    else:
        better = B_LABEL if d["mean"] > 0 else A_LABEL
        text += (f"These numbers indicate that {better} answered more questions right on this subset, "
                 "under one query run per condition; they do not show how large the difference would be "
                 "on other questions, models, or runs.")
    return [text]


def covers_zero(d: dict) -> bool:
    return d["ci95"][0] <= 0 <= d["ci95"][1]


def support_section(a: dict, b: dict | None, paired: dict | None, graph_md: str | None) -> list[str]:
    """Plain statements of what the results show, each derived from the numbers it cites."""
    lines = ["## What the numbers support and do not support", ""]
    if not (b and paired):
        return lines + [pending("needs both scored runs and the paired comparison"), ""]
    groups_ = paired["groups"]
    g = groups_["overall"]
    o, d = g["outcomes"]["em_alias"], g["difference"]["em_alias"]
    em = f"EM with aliases {pct(a['overall']['em_alias']['mean'])} ({A_LABEL}) and " \
         f"{pct(b['overall']['em_alias']['mean'])} ({B_LABEL})"
    shown = not covers_zero(d) and o["mcnemar_p"] < 0.05
    text = (f"- **Answer accuracy.** {em}: a paired difference of {diff_cell(d)} points, "
            f"McNemar p {p_value(o['mcnemar_p'])}, {o['a_only']} vs {o['b_only']} questions right in only one condition.")
    if paired.get("groups_excluding"):
        ge = paired["groups_excluding"]["overall"]
        oe, de = ge["outcomes"]["em_alias"], ge["difference"]["em_alias"]
        shown_e = not covers_zero(de) and oe["mcnemar_p"] < 0.05
        text += (f" Without question(s) " + ", ".join(f"`{q}`" for q in paired["excluded"])
                 + f" (n = {ge['n']}): {diff_cell(de)} points, McNemar p {p_value(oe['mcnemar_p'])}.")
    else:
        shown_e = shown
    if not shown and not shown_e:
        text += (" The numbers do not show that the ontology changed answer accuracy in either direction; "
                 "they also do not show that it had no effect, since an interval this wide is consistent "
                 "with a sizable gain or loss.")
    else:
        text += " The difference is outside what the interval and test attribute to chance in at least one version."
    lines.append(text)

    types = [t for t in groups_ if t != "overall"]
    sizes = f"{min(groups_[t]['n'] for t in types)} to {max(groups_[t]['n'] for t in types)}"
    apart = [t for t in types for m in ("em_alias", "f1_alias") if not covers_zero(groups_[t]["difference"][m])]
    lines.append(
        "- **Per question type.** " + (
            "Every per-type interval for EM and F1 with aliases includes zero, so no type shows a difference; "
            f"with {sizes} questions per type the intervals are wide." if not apart else
            "Intervals excluding zero: " + ", ".join(sorted(set(apart))) + f"; each type has {sizes} questions."))

    r = g["difference"]["retrieval_recall"]
    drops = [f"{t} {diff_cell(groups_[t]['difference']['retrieval_recall'])}" for t in types
             if groups_[t]["difference"]["retrieval_recall"]["mean"] < 0]
    lines.append(
        f"- **Retrieval.** Recall of gold paragraphs: {pct(a['overall']['retrieval_recall']['mean'])} ({A_LABEL}) and "
        f"{pct(b['overall']['retrieval_recall']['mean'])} ({B_LABEL}), difference {diff_cell(r)}. "
        + ("The interval includes zero, so a retrieval loss is not shown. " if covers_zero(r)
           else "The interval excludes zero. ")
        + (f"Types with lower recall under {B_LABEL}: {'; '.join(drops)}." if drops else ""))

    inf = groups_.get("inference")
    if inf:
        oi = inf["outcomes"]["em_alias"]
        ra, rb = oi["both_right"] + oi["a_only"], oi["both_right"] + oi["b_only"]
        full = all(s["retrieval_recall"] == 1 for run in (a, b) for s in run["per_question"]
                   if s["type"] == "inference")
        lines.append(
            f"- **Inference questions.** {A_LABEL} answered {ra} and {B_LABEL} {rb} of {inf['n']} right"
            + (", with every gold paragraph retrieved in both conditions" if full else "")
            + f" (F1 with aliases difference {diff_cell(inf['difference']['f1_alias'])}). "
            + ("The ontology did not make any of them answerable. " if rb == 0 else "")
            + "See the next section.")

    rows = markdown_table(graph_md, "Metrics") if graph_md else {}
    header = rows.get("", [])
    if A_LABEL in header and B_LABEL in header and "Entity-type conformance" in rows:
        ia, ib = header.index(A_LABEL), header.index(B_LABEL)
        conf = "; ".join(f"{name.lower()} {rows[name][ia]} vs {rows[name][ib]}"
                         for name in ("Entity-type conformance", "Relation conformance") if name in rows)
        lines.append(
            f"- **Graph structure.** The two graphs differ: {conf} ({A_LABEL} vs {B_LABEL}). "
            "This describes one graph per condition and is not a sampling estimate. Together with the answer "
            "results above, the numbers do not show that the more ontology-conformant graph led to better answers.")
    return lines + [""]


def follow_up() -> list[str]:
    return ["## Follow-up work", "", *(f"- {item}" for item in FOLLOW_UP), ""]


def structure_table(graph_md: str | None, src: str) -> list[str]:
    lines = ["## Graph structure", ""]
    if graph_md is None:
        return lines + [pending(f"`{src}` (SCRUM-34) is not on this branch yet"), ""]
    rows = markdown_table(graph_md, "Metrics")
    header = rows.get("", [])
    if A_LABEL not in header or B_LABEL not in header:
        raise SystemExit(f"{src}: the metrics table has no '{A_LABEL}' and '{B_LABEL}' columns")
    ia, ib = header.index(A_LABEL), header.index(B_LABEL)
    lines += [
        f"From `{src}` (`scripts/graph_metrics.py`, rules in its docstring). The baseline prompt never "
        "showed the ontology, so its conformance only measures how close LightRAG's default names are "
        "to the ontology's.",
        "",
        f"| Measure | {A_LABEL} | {B_LABEL} |",
        "|---|---|---|",
    ]
    for name in STRUCTURE_ROWS:
        if name not in rows:
            lines.append(f"| {name} | {PENDING} | {PENDING} |")
            continue
        lines.append(f"| {name} | {rows[name][ia]} | {rows[name][ib]} |")
    return lines + [""]


def cost_table(ia: dict | None, ib: dict | None, qa: dict | None, qb: dict | None, src: dict) -> list[str]:
    def col(f, summary):
        return f(summary) if summary else PENDING

    rows = [
        ("Index sessions", lambda s: str(s["sessions"]), ia, ib),
        ("Index wall-clock, all sessions", lambda s: f"{s['wall_s']:,.1f} s ({s['wall_s'] / 3600:.1f} h)", ia, ib),
        ("Seconds per paragraph, all sessions", lambda s: f"{s['wall_s'] / s['paragraphs']:.1f}", ia, ib),
        ("Seconds per paragraph, completed session",
         lambda s: f"{s['completed_s_per_paragraph']} ({s['completed_paragraphs']} paragraphs)", ia, ib),
        ("Index LLM tokens, prompt + completion",
         lambda s: f"{s['llm_prompt']:,} + {s['llm_completion']:,}"
         + (f" ({s['sessions_without_tokens']} session(s) not recorded)" if s["sessions_without_tokens"] else ""),
         ia, ib),
        ("Index LLM calls", lambda s: f"{s['llm_calls']:,}", ia, ib),
        ("Index embedding tokens", lambda s: f"{s['embedding_tokens']:,}", ia, ib),
        ("Paragraphs processed", lambda s: f"{s['processed']} of {s['paragraphs']}", ia, ib),
        ("Query wall-clock", lambda s: f"{s['wall_s']:,.1f} s ({s['wall_s'] / 3600:.1f} h)", qa, qb),
        ("Query seconds per question", lambda s: f"{s['mean_s']:.1f}", qa, qb),
        ("Query LLM tokens, prompt + completion", lambda s: f"{s['llm_prompt']:,} + {s['llm_completion']:,}", qa, qb),
        ("Query LLM calls", lambda s: f"{s['llm_calls']:,}", qa, qb),
    ]
    lines = [
        "## Cost",
        "",
        f"From the run manifests `{src['a_manifest']}` and `{src['b_manifest']}`. Wall-clock for a "
        "completed index session is its recorded `indexing_wall_s`; for an interrupted session it is "
        "its end time minus its start time. Token counts are Ollama-reported.",
        "",
        f"| Measure | {A_LABEL} | {B_LABEL} |",
        "|---|---|---|",
    ]
    lines += [f"| {name} | {col(f, sa)} | {col(f, sb)} |" for name, f, sa, sb in rows]
    return lines + [""]


def provenance(ia, ib, qa, qb, a, b) -> list[str]:
    def commit(s):
        return f"`{s['commit'][:7]}`" + (" (dirty)" if s["dirty"] else "") if s else PENDING

    lines = [
        "## Provenance",
        "",
        f"| | {A_LABEL} | {B_LABEL} |",
        "|---|---|---|",
        f"| Index commit | {commit(ia)} | {commit(ib)} |",
        f"| Query commit | {commit(qa)} | {commit(qb)} |",
        f"| Shared config sha256 (query) | " + " | ".join(
            f"`{s['config_sha256'][:12]}…`" if s else PENDING for s in (qa, qb)) + " |",
        f"| Query seed, LLM cache | " + " | ".join(
            f"{s['seed']}, {'on' if s['llm_cache'] else 'off'}" if s else PENDING for s in (qa, qb)) + " |",
        f"| Results sha256 | " + " | ".join(
            f"`{s['provenance']['results_sha256'][:12]}…`" if s else PENDING for s in (a, b)) + " |",
        f"| Query on an incomplete index | " + " | ".join(
            ("yes" if s["index_incomplete"] else "no") if s else PENDING for s in (qa, qb)) + " |",
        f"| Answer-normalization fallback rows | " + " | ".join(
            str(s["fallback_rows"]) if s else PENDING for s in (qa, qb)) + " |",
        "",
    ]
    return lines


def fallback_section(qa, qb, questions, aliases: dict[str, list[str]] | None, src: dict) -> list[str]:
    """Every row the answer-normalization fallback changed, with its raw and normalized answer."""
    alias_note = "the gold answer and its aliases" if aliases is not None else (
        f"the gold answer only (`{src['aliases']}` not found)")
    lines = [
        "## Answer normalization fallback",
        "",
        "The query stores the model's raw answer and a normalized one (`normalize_answer` in "
        "`scripts/run_condition.py`), and scores the normalized one. The rows the rule changed, "
        "beyond stripping whitespace, are listed in each query manifest. Both answers are shown "
        f"exactly, as JSON strings, and both are scored against {alias_note}.",
        "",
    ]
    rows = []
    for label, s in ((A_LABEL, qa), (B_LABEL, qb)):
        if s is None:
            lines.append(f"- **{label}:** {pending('query manifest not committed yet')}")
        else:
            lines.append(f"- **{label}:** {len(s['fallback_changed'])} row(s) changed.")
            rows += [(label, c) for c in s["fallback_changed"]]
    lines.append("")
    if not rows:
        return lines
    if questions is None:
        return lines + [pending("question text and gold answers need --questions"), ""]
    lines += [
        "| Condition | # | Question | Gold | Raw answer | Normalized answer "
        "| EM (aliases), raw / normalized | F1 (aliases), raw / normalized |",
        "|---|---|---|---|---|---|---|---|",
    ]
    changed_score = 0
    for label, c in rows:
        q = questions[c["question_id"]]
        golds = [q["answer"], *(aliases or {}).get(q["answer_id"], [])]
        em = [score.best(score.exact_match_score, c[k], golds) for k in ("raw", "normalized")]
        f1 = [score.best(score.f1_score, c[k], golds) for k in ("raw", "normalized")]
        changed_score += em[0] != em[1] or f1[0] != f1[1]
        lines.append(
            f"| {label} | {c['row']} | {esc(q['question'])} (`{c['question_id']}`) | {esc(q['answer'])} | "
            f"`{esc(json.dumps(c['raw'], ensure_ascii=False))}` | "
            f"`{esc(json.dumps(c['normalized'], ensure_ascii=False))}` | "
            f"{em[0]:.0f} / {em[1]:.0f} | {f1[0]:.2f} / {f1[1]:.2f} |")
    lines += ["", f"The normalization changed the score of {changed_score} of these {len(rows)} row(s).",
              "", FALLBACK_KNOWN_BUG]
    return lines + [""]


def failed_gold(questions: dict | None, failed: dict[str, list[str]]) -> dict[str, list[str]]:
    """question_id -> labels of the conditions in whose index one of its gold paragraphs failed."""
    out: dict[str, list[str]] = {}
    for qid, q in (questions or {}).items():
        for label, ids in failed.items():
            if set(q["gold_paragraph_ids"]) & set(ids):
                out.setdefault(qid, []).append(label)
    return out


def select_cases(a: dict, b: dict | None, affected: dict[str, list[str]]) -> list[str]:
    by_b = {s["question_id"]: s for s in b["per_question"]} if b else {}
    chosen = []
    for qtype in score.TYPES:
        candidates = []
        for i, s in enumerate(a["per_question"]):
            if s["type"] != qtype:
                continue
            ra = s["em_alias"] == 1
            if b:
                rb = by_b[s["question_id"]]["em_alias"] == 1
                if ra and rb:
                    continue
                candidates.append((0 if ra != rb else 1, i, s["question_id"]))
            elif not ra:
                candidates.append((1, i, s["question_id"]))
        chosen += [qid for _, _, qid in sorted(candidates)[:CASES_PER_TYPE]]
    order = {s["question_id"]: i for i, s in enumerate(a["per_question"])}
    chosen += [qid for qid in sorted(affected, key=order.get) if qid not in chosen]
    return chosen


def reason(qid: str, label: str, s: dict | None, affected: dict, notes: dict, entities: dict) -> str:
    if s is None:
        return PENDING
    if s["em_alias"] == 1:
        return "right"
    note = notes.get(qid, {}).get(label)
    if note:
        return note
    if label in affected.get(qid, []):
        return "retrieval (gold paragraph failed in the index)"
    if s["retrieval_recall"] < 1:
        return "retrieval (gold paragraph not retrieved)"
    gold = score.normalize_answer(s["gold_answer"])
    if label in entities and gold not in ("yes", "no"):
        if gold in entities[label]:
            return "answer generation (gold retrieved, answer entity in the graph)"
        return "extraction (answer entity not in the graph)"
    return f"{PENDING}: extraction or answer generation; decide by hand"


def recall_text(s: dict | None) -> str:
    if s is None:
        return PENDING
    r = s["retrieval_recall"]
    return "all" if r == 1 else "none" if r == 0 else f"{r:.2f}"


def failure_cases(a, b, questions, affected, notes, entities, src) -> list[str]:
    lines = ["## Failure cases", ""]
    chosen = select_cases(a, b, affected)
    by_a = {s["question_id"]: s for s in a["per_question"]}
    by_b = {s["question_id"]: s for s in b["per_question"]} if b else {}
    lines += [
        "Selected by the rule in `scripts/main_results.py` (two per question type where not both "
        "conditions are right, disagreements first, plus every question with a gold paragraph that "
        "failed in an index). \"Gold retrieved\" is the share of the question's gold paragraphs among "
        "the retrieved paragraphs. Reasons follow the rules in the script docstring"
        + (f"; hand-written ones are from `{src['notes']}`." if notes else "."),
        "",
    ]
    if not b:
        lines += [pending("provisional selection from the baseline alone; ontology v2 answers not scored yet"), ""]
    lines += [
        f"| # | Type | Question | Gold | {A_LABEL} answer | {B_LABEL} answer | Gold retrieved ({A_LABEL} / {B_LABEL}) "
        f"| Likely reason, {A_LABEL} | Likely reason, {B_LABEL} |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for n, qid in enumerate(chosen, start=1):
        sa, sb = by_a[qid], by_b.get(qid)
        text = esc(questions[qid]["question"]) if questions else pending("question text needs --questions")
        lines.append(
            f"| {n} | {sa['type']} | {text} (`{qid}`) | {esc(sa['gold_answer'])} | {esc(sa['predicted_answer'])} | "
            f"{esc(sb['predicted_answer']) if sb else PENDING} | {recall_text(sa)} / {recall_text(sb)} | "
            f"{reason(qid, A_LABEL, sa, affected, notes, entities)} | {reason(qid, B_LABEL, sb, affected, notes, entities)} |"
        )
    for qid, labels in affected.items():
        lines += ["", f"`{qid}`: a gold paragraph failed in the {' and '.join(labels)} index; see "
                      "`docs/results/ontology-v2-study50-index.md`."]
    return lines + [""]


def inference_section(a, b) -> list[str]:
    by_b = {s["question_id"]: s for s in b["per_question"]} if b else {}
    rows = [s for s in a["per_question"] if s["type"] == "inference"]
    lines = [
        "## Inference questions",
        "",
        f"All {len(rows)} inference questions. Right is EM with aliases.",
        "",
        f"| # | Question ID | Gold | {A_LABEL} | {B_LABEL} | Right ({A_LABEL} / {B_LABEL}) | Gold retrieved ({A_LABEL} / {B_LABEL}) |",
        "|---|---|---|---|---|---|---|",
    ]
    for n, s in enumerate(rows, start=1):
        t = by_b.get(s["question_id"])
        lines.append(f"| {n} | `{s['question_id']}` | {esc(s['gold_answer'])} | {esc(s['predicted_answer'])} | "
                     f"{esc(t['predicted_answer']) if t else PENDING} | {s['em_alias']:.0f} / "
                     f"{format(t['em_alias'], '.0f') if t else PENDING} | {recall_text(s)} / {recall_text(t)} |")
    ra = sum(s["em_alias"] == 1 for s in rows)
    lines += ["", f"{A_LABEL}: {ra} of {len(rows)} right."
              + (f" {B_LABEL}: {sum(by_b[s['question_id']]['em_alias'] == 1 for s in rows)} of {len(rows)} right."
                 if b else f" {pending(B_LABEL + ' not scored yet')}"), ""]
    return lines


def failed_line(ib: dict | None) -> str:
    if ib is None:
        return f"- **Ontology index failures.** {pending('ontology index manifest not on this branch yet')}"
    failed = ib["failed_ids"]
    if not failed:
        return "- **No paragraph failed in the ontology index.**"
    return (f"- **{len(failed)} paragraph(s) failed in the ontology index:** " + ", ".join(f"`{p}`" for p in failed)
            + f" ({ib['processed']} of {ib['paragraphs']} processed). See "
            "`docs/results/ontology-v2-study50-index.md` and the failure cases above.")


def limitations(a, ia, ib, qa, qb, dup_md: str | None, src: dict) -> list[str]:
    n = a["overall"]["n"]
    repeats = sorted(set((qa or {}).get("repeat_tags", [])) | set((qb or {}).get("repeat_tags", [])))
    precision = markdown_table(dup_md, "Precision").get("both") if dup_md else None
    lines = [
        "## Limitations",
        "",
        f"- **{n} questions.** Each type has "
        + ", ".join(f"{agg['n']} ({t})" for t, agg in a["by_type"].items())
        + " questions, so the per-type intervals are wide.",
        "- **One query run per condition.** "
        + (f"Repeated query runs exist ({', '.join(repeats)}) but are not in this table."
           if repeats else "Each condition was queried once, with seed "
           f"{(qa or {}).get('seed', PENDING)}; repeats (SCRUM-35) were not done, so run-to-run variation "
           "is not measured."),
        f"- **A local 7B model.** Extraction and answers both use `{(ia or {}).get('model', PENDING)}` "
        "through Ollama; a larger model could change both conditions.",
        "- **The ontology was revised once after the smoke run.** v2 adds the Date type after the "
        "smoke10 comparison (`docs/results/ontology-v2-vs-v1-smoke10.md`), so the ontology was "
        "tuned on 10 of these 50 questions.",
        failed_line(ib),
        "- **The duplicate-entity metric has low precision.** "
        + (f"Hand-checked precision was {precision[-1]} on the smoke10 graphs (`{src['dup']}`), "
           "so the duplicate rates in the structure table count flagged entities, not confirmed duplicates."
           if precision else pending(f"`{src['dup']}` precision table not found")),
    ]
    if qa and qa["dirty"]:
        lines.append(f"- **The baseline query ran from a dirty working tree** (commit `{qa['commit'][:7]}`), "
                     "as its manifest records.")
    return lines + [""]


def document(args) -> str:
    src = {k: shown(getattr(args, k)) for k in
           ("a_scores", "b_scores", "paired", "a_manifest", "b_manifest", "graph_metrics", "dup", "notes",
            "aliases")}
    a = read_json(args.a_scores)
    if a is None:
        raise SystemExit(f"No baseline scores: {src['a_scores']}")
    b, paired = read_json(args.b_scores), read_json(args.paired)
    ma = read_json(args.a_manifest)
    mb = read_json(args.b_manifest)
    if mb is None and args.b_index_manifest.exists():
        mb = read_json(args.b_index_manifest)
        src["b_manifest"] = shown(args.b_index_manifest)
    ia, ib, qa, qb = index_summary(ma), index_summary(mb), query_summary(ma), query_summary(mb)
    questions = load_questions(args.questions)
    aliases = None
    if questions is not None and args.aliases.exists():
        aliases = score.load_aliases(args.aliases, {q["answer_id"] for q in questions.values()})
    notes = read_json(args.notes) or {}
    graph_md = args.graph_metrics.read_text(encoding="utf-8") if args.graph_metrics.exists() else None
    dup_md = args.dup.read_text(encoding="utf-8") if args.dup.exists() else None
    failed = {label: s["failed_ids"] for label, s in ((A_LABEL, ia), (B_LABEL, ib)) if s and s["failed_ids"]}
    affected = failed_gold(questions, failed)
    entities = {}
    for spec in args.graph:
        label, _, run_dir = spec.partition("=")
        entities[label] = graph_entities(Path(run_dir))

    lines = []
    lines += main_table(a, b, paired, src)
    lines += support_section(a, b, paired, graph_md)
    lines += inference_section(a, b)
    lines += structure_table(graph_md, src["graph_metrics"])
    lines += cost_table(ia, ib, qa, qb, src)
    lines += provenance(ia, ib, qa, qb, a, b)
    lines += fallback_section(qa, qb, questions, aliases, src)
    lines += failure_cases(a, b, questions, affected, notes, entities, src)
    lines += limitations(a, ia, ib, qa, qb, dup_md, src)
    lines += follow_up()
    body = "\n".join(lines)
    intro = ("Written by `scripts/main_results.py` from committed files; every number below is read from "
             "the file named with it.")
    if re.search(rf"\b{PENDING}\b", body):
        intro += f" Lines starting with {PENDING} mark parts whose input does not exist yet."
    return "\n".join(["# Main results: baseline vs ontology v2, study50 (SCRUM-22, SCRUM-23)", "", intro, "", body])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for name, default in [
        ("a-scores", "baseline-study50-scores.json"),
        ("b-scores", "ontology-v2-study50-scores.json"),
        ("paired", "paired-ontology-v2-vs-baseline-study50.json"),
        ("a-manifest", "baseline-study50-manifest.json"),
        ("b-manifest", "ontology-v2-study50-manifest.json"),
        ("b-index-manifest", "ontology-v2-study50-index-manifest.json"),
        ("graph-metrics", "graph-metrics-study50.md"),
        ("dup", "duplicate-sample-smoke10.md"),
        ("notes", "failure-notes-study50.json"),
    ]:
        parser.add_argument(f"--{name}", type=Path, default=DOCS / default)
    parser.add_argument("--questions", type=Path, default=freeze_subset.PROCESSED_DIR / QUESTIONS_FILE)
    parser.add_argument("--aliases", type=Path, default=score.ALIASES_PATH,
                        help="id_aliases.json, to score the normalization fallback's raw answers")
    parser.add_argument("--graph", action="append", default=[], metavar="LABEL=RUN_DIR",
                        help="a condition's run directory, for the extraction vs answer-generation rule")
    parser.add_argument("--out", type=Path, default=DOCS / "main-results.md")
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--require-complete", action="store_true", help="fail if any part is PENDING")
    args = parser.parse_args(argv)
    labels = {spec.partition("=")[0] for spec in args.graph}
    if labels - {A_LABEL, B_LABEL}:
        parser.error(f"--graph labels must be '{A_LABEL}' or '{B_LABEL}'")
    if args.out.exists() and not args.overwrite:
        raise SystemExit(f"Refusing to overwrite {shown(args.out)}; pass --overwrite to replace.")
    text = document(args)
    count = len(re.findall(rf"\b{PENDING}\b", text))
    if count and args.require_complete:
        raise SystemExit(f"{count} PENDING parts remain; not written")
    args.out.write_text(text, encoding="utf-8")
    print(f"Wrote {shown(args.out)}; {count} PENDING")
    return 0


if __name__ == "__main__":
    sys.exit(main())
