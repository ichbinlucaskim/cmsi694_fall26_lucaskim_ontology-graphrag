"""Paired comparison of two scored runs on the same questions (SCRUM-22).

    python scripts/compare_paired.py \\
        --a docs/results/baseline-study50-scores.json --a-label baseline \\
        --b docs/results/ontology-v2-study50-scores.json --b-label "ontology v2" \\
        --exclude 8ecf15540bdb11eba7f7acde48001122 \\
        --out-json docs/results/paired-ontology-v2-vs-baseline-study50.json \\
        --out-md docs/results/paired-ontology-v2-vs-baseline-study50.md

Reads two scores.json files written by scripts/score.py and pairs their rows
by question_id; both must score the same questions. Nothing is written unless
--out-json or --out-md is given, and an existing output file is refused unless
--overwrite is given. Run A is the reference: every difference is B minus A.

For each group (overall, then each question type in score.py's order):

- Outcomes, for EM and for EM with aliases (em, em_alias in scores.json; a
  question is right when the score is 1): both right, A only, B only, both
  wrong.
- Exact McNemar test on those outcomes: with b = A only and c = B only, the
  two-sided p-value is min(1, 2 * P(X <= min(b, c))) for X ~ Binomial(b + c,
  1/2), computed exactly; p = 1 when b + c = 0.
- Paired differences, B minus A, in the mean of em, em_alias, f1, f1_alias and
  retrieval_recall, each with a percentile bootstrap 95% interval: the
  per-question differences are resampled with score.bootstrap_ci, the same
  procedure as score.py (1,000 resamples with replacement over questions,
  random.Random(694) seeded afresh for each group and metric, bounds at
  sorted means [25] and [974]). Resampling the differences resamples whole
  questions, so the pairing is kept.

--exclude QID (repeatable) adds a second set of groups computed without those
questions, for example a question whose gold paragraph is missing from one
index. The main groups always use every question.

Standard library only.
"""

import argparse
import hashlib
import json
import sys
from fractions import Fraction
from math import comb
from pathlib import Path

import score

ROOT = Path(__file__).resolve().parent.parent
RIGHT_METRICS = ["em", "em_alias"]
DIFF_METRICS = score.METRICS
LABELS = {"em": "EM", "em_alias": "EM (aliases)", "f1": "F1", "f1_alias": "F1 (aliases)",
          "retrieval_recall": "Retrieval recall"}


def mcnemar_exact(b: int, c: int) -> float:
    """Two-sided exact McNemar p-value for b and c discordant pairs."""
    n = b + c
    if n == 0:
        return 1.0
    tail = sum(Fraction(comb(n, k), 2 ** n) for k in range(min(b, c) + 1))
    return float(min(Fraction(1), 2 * tail))


def outcomes(pairs: list[tuple[dict, dict]], metric: str) -> dict:
    counts = {"both_right": 0, "a_only": 0, "b_only": 0, "both_wrong": 0}
    for a, b in pairs:
        ra, rb = a[metric] == 1, b[metric] == 1
        counts["both_right" if ra and rb else "a_only" if ra else "b_only" if rb else "both_wrong"] += 1
    counts["mcnemar_p"] = mcnemar_exact(counts["a_only"], counts["b_only"])
    return counts


def difference(pairs: list[tuple[dict, dict]], metric: str) -> dict:
    diffs = [b[metric] - a[metric] for a, b in pairs]
    return {
        "a_mean": score.mean([a[metric] for a, _ in pairs]),
        "b_mean": score.mean([b[metric] for _, b in pairs]),
        "mean": score.mean(diffs),
        "ci95": score.bootstrap_ci(diffs),
    }


def group(pairs: list[tuple[dict, dict]]) -> dict:
    return {
        "n": len(pairs),
        "outcomes": {m: outcomes(pairs, m) for m in RIGHT_METRICS},
        "difference": {m: difference(pairs, m) for m in DIFF_METRICS},
    }


def groups(pairs: list[tuple[dict, dict]]) -> dict:
    present = {a["type"] for a, _ in pairs}
    types = [t for t in score.TYPES if t in present] + sorted(present - set(score.TYPES))
    out = {"overall": group(pairs)}
    out.update({t: group([p for p in pairs if p[0]["type"] == t]) for t in types})
    return out


def pair_rows(a: dict, b: dict) -> list[tuple[dict, dict]]:
    """Rows of A and B paired by question_id, in A's order."""
    by_b = {s["question_id"]: s for s in b["per_question"]}
    ids_a = [s["question_id"] for s in a["per_question"]]
    if len(set(ids_a)) != len(ids_a) or set(ids_a) != set(by_b) or len(by_b) != len(b["per_question"]):
        raise SystemExit("The two score files do not score the same questions")
    pairs = []
    for s in a["per_question"]:
        t = by_b[s["question_id"]]
        if s["type"] != t["type"] or s["gold_answer"] != t["gold_answer"]:
            raise SystemExit(f"{s['question_id']}: type or gold answer differs between the score files")
        pairs.append((s, t))
    return pairs


def compare(a: dict, b: dict, exclude: list[str] | None = None) -> dict:
    pairs = pair_rows(a, b)
    exclude = list(exclude or [])
    unknown = set(exclude) - {s["question_id"] for s, _ in pairs}
    if unknown:
        raise SystemExit("--exclude names questions not in the score files: " + ", ".join(sorted(unknown)))
    kept = [p for p in pairs if p[0]["question_id"] not in exclude]
    return {
        "groups": groups(pairs),
        "excluded": exclude,
        "groups_excluding": groups(kept) if exclude else None,
        "per_question": [
            {"question_id": s["question_id"], "type": s["type"], "gold_answer": s["gold_answer"],
             "a_answer": s["predicted_answer"], "b_answer": t["predicted_answer"],
             **{f"a_{m}": s[m] for m in DIFF_METRICS}, **{f"b_{m}": t[m] for m in DIFF_METRICS}}
            for s, t in pairs
        ],
    }


def describe(path: Path, label: str, scores: dict) -> dict:
    shown = path.resolve()
    return {
        "label": label,
        "scores_file": str(shown.relative_to(ROOT)) if shown.is_relative_to(ROOT) else str(shown),
        "scores_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "results_sha256": scores["provenance"]["results_sha256"],
        "subset": scores.get("subset"),
    }


def pct(v: float) -> str:
    return f"{100 * v:+.1f}" if v else "0.0"


def p_value(p: float) -> str:
    return "1" if p == 1 else f"{p:.4f}" if p >= 0.0001 else f"{p:.1e}"


def tables(groups_: dict, a: str, b: str) -> list[str]:
    lines = [
        f"| Group | n | Right by | Both right | {a} only | {b} only | Both wrong | McNemar exact p |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for name, g in groups_.items():
        for m in RIGHT_METRICS:
            o = g["outcomes"][m]
            lines.append(f"| {name} | {g['n']} | {LABELS[m]} | {o['both_right']} | {o['a_only']} | "
                         f"{o['b_only']} | {o['both_wrong']} | {p_value(o['mcnemar_p'])} |")
    lines += [
        "",
        f"Differences are {b} minus {a}, in percentage points, with the bootstrap 95% interval.",
        "",
        "| Group | n | " + " | ".join(LABELS[m] for m in DIFF_METRICS) + " |",
        "|---|---|" + "---|" * len(DIFF_METRICS),
    ]
    for name, g in groups_.items():
        cells = [f"{pct(d['mean'])} [{pct(d['ci95'][0])}, {pct(d['ci95'][1])}]"
                 for d in (g["difference"][m] for m in DIFF_METRICS)]
        lines.append(f"| {name} | {g['n']} | " + " | ".join(cells) + " |")
    return lines


def markdown(report: dict) -> str:
    a, b = report["a"]["label"], report["b"]["label"]
    lines = [
        f"# Paired comparison: {b} vs {a}, {report['a']['subset']} (SCRUM-22)",
        "",
        "Written by `scripts/compare_paired.py`, which documents the method in its docstring.",
        "",
        "| Run | Scores file | Scores sha256 | Results sha256 |",
        "|---|---|---|---|",
    ]
    for side in ("a", "b"):
        r = report[side]
        lines.append(f"| {r['label']} | `{r['scores_file']}` | `{r['scores_sha256'][:12]}…` | `{r['results_sha256'][:12]}…` |")
    lines += ["", "## All questions", ""] + tables(report["groups"], a, b)
    if report["groups_excluding"]:
        lines += ["", "## Excluding " + ", ".join(f"`{q}`" for q in report["excluded"]), ""]
        lines += tables(report["groups_excluding"], a, b)
    lines += [
        "",
        "## Per question",
        "",
        f"| # | Question ID | Type | Gold | {a} | {b} | EM (aliases) {a} / {b} | Recall {a} / {b} |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for n, q in enumerate(report["per_question"], start=1):
        cells = [q["gold_answer"], q["a_answer"], q["b_answer"]]
        cells = [c.replace("|", "\\|") for c in cells]
        lines.append(f"| {n} | `{q['question_id']}` | {q['type']} | {' | '.join(cells)} | "
                     f"{q['a_em_alias']:.0f} / {q['b_em_alias']:.0f} | "
                     f"{q['a_retrieval_recall']:.2f} / {q['b_retrieval_recall']:.2f} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--a", type=Path, required=True, help="scores.json of the reference run")
    parser.add_argument("--b", type=Path, required=True, help="scores.json of the compared run")
    parser.add_argument("--a-label", default="A")
    parser.add_argument("--b-label", default="B")
    parser.add_argument("--exclude", action="append", default=[], metavar="QID",
                        help="also report the groups without this question (repeatable)")
    parser.add_argument("--out-json", type=Path)
    parser.add_argument("--out-md", type=Path)
    parser.add_argument("--overwrite", action="store_true", help="replace existing output files")
    args = parser.parse_args(argv)
    outputs = [p for p in (args.out_json, args.out_md) if p is not None]
    existing = [p for p in outputs if p.exists()]
    if existing and not args.overwrite:
        raise SystemExit("Refusing to overwrite " + ", ".join(map(str, existing)) + "; pass --overwrite to replace.")

    a, b = (json.loads(p.read_text(encoding="utf-8")) for p in (args.a, args.b))
    report = {"a": describe(args.a, args.a_label, a), "b": describe(args.b, args.b_label, b),
              "method": {"difference": "B minus A",
                         "bootstrap": {"resamples": score.BOOTSTRAP_RESAMPLES, "seed": score.BOOTSTRAP_SEED},
                         "mcnemar": "exact two-sided binomial on discordant pairs"},
              **compare(a, b, args.exclude)}
    if args.out_json:
        args.out_json.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.out_md:
        args.out_md.write_text(markdown(report), encoding="utf-8")
    o = report["groups"]["overall"]
    for m in RIGHT_METRICS:
        c = o["outcomes"][m]
        print(f"{LABELS[m]}: both right {c['both_right']}, {args.a_label} only {c['a_only']}, "
              f"{args.b_label} only {c['b_only']}, both wrong {c['both_wrong']}, McNemar p {p_value(c['mcnemar_p'])}")
    for m in DIFF_METRICS:
        d = o["difference"][m]
        print(f"{LABELS[m]} difference {pct(d['mean'])} [{pct(d['ci95'][0])}, {pct(d['ci95'][1])}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
