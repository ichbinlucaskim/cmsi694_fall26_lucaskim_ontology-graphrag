"""Tests for scripts/main_results.py (SCRUM-23).

    python -m unittest discover -s tests

No model is called and no file under docs/ is written: every input and the
output are in a temporary directory.
"""

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import main_results as mr  # noqa: E402


def row(qid, qtype, right, recall=1.0, gold="Paris", answer=None):
    return {"question_id": qid, "type": qtype, "gold_answer": gold,
            "predicted_answer": answer or (gold if right else "unknown"),
            "em": float(right), "em_alias": float(right), "f1": float(right), "f1_alias": float(right),
            "retrieval_recall": recall}


# A: q1 inference wrong, q2 inference wrong, q3 inference right, q4 comparison wrong.
# B: q1 right (disagreement), q2 wrong (both wrong), q3 right (both right), q4 wrong.
A_ROWS = [row("q1", "inference", 0), row("q2", "inference", 0), row("q3", "inference", 1),
          row("q4", "comparison", 0, recall=0.5, gold="yes")]
B_ROWS = [row("q1", "inference", 1), row("q2", "inference", 0), row("q3", "inference", 1),
          row("q4", "comparison", 0, recall=0.5, gold="yes")]


class TableTest(unittest.TestCase):
    def test_markdown_table(self):
        text = "# T\n\n## Metrics\n\n| Measure | baseline | ontology v2 |\n|---|---|---|\n| Entities | 3 | 4 |\n\nend\n"
        rows = mr.markdown_table(text, "Metrics")
        self.assertEqual(rows[""], ["baseline", "ontology v2"])
        self.assertEqual(rows["Entities"], ["3", "4"])
        self.assertEqual(mr.markdown_table(text, "Missing"), {})


class CasesTest(unittest.TestCase):
    def test_selection_with_both_runs(self):
        a, b = {"per_question": A_ROWS}, {"per_question": B_ROWS}
        # inference: q1 (disagreement) before q2 (both wrong); q3 both right is never chosen.
        self.assertEqual(mr.select_cases(a, b, {}), ["q1", "q2", "q4"])
        # A question with a failed gold paragraph is added at the end.
        self.assertEqual(mr.select_cases(a, b, {"q3": ["ontology v2"]}), ["q1", "q2", "q4", "q3"])

    def test_selection_with_baseline_only(self):
        self.assertEqual(mr.select_cases({"per_question": A_ROWS}, None, {}), ["q1", "q2", "q4"])

    def test_reasons(self):
        s = A_ROWS[0]
        self.assertEqual(mr.reason("q3", "baseline", A_ROWS[2], {}, {}, {}), "right")
        self.assertEqual(mr.reason("q1", "baseline", s, {}, {"q1": {"baseline": "hand note"}}, {}), "hand note")
        self.assertEqual(mr.reason("q1", "ontology v2", s, {"q1": ["ontology v2"]}, {}, {}),
                         "retrieval (gold paragraph failed in the index)")
        self.assertEqual(mr.reason("q4", "baseline", A_ROWS[3], {}, {}, {}),
                         "retrieval (gold paragraph not retrieved)")
        self.assertEqual(mr.reason("q1", "baseline", s, {}, {}, {"baseline": {"paris"}}),
                         "answer generation (gold retrieved, answer entity in the graph)")
        self.assertEqual(mr.reason("q1", "baseline", s, {}, {}, {"baseline": {"london"}}),
                         "extraction (answer entity not in the graph)")
        self.assertTrue(mr.reason("q1", "baseline", s, {}, {}, {}).startswith("PENDING"))
        self.assertEqual(mr.reason("q1", "baseline", None, {}, {}, {}), "PENDING")


class FallbackTest(unittest.TestCase):
    QUESTIONS = {"q1": {"question": "Which film, X or Mr. Ace?", "answer": "X Lying", "answer_id": "Q1"},
                 "q2": {"question": "Who?", "answer": "Alexandra", "answer_id": "Q2"}}
    SRC = {"aliases": "al.jsonl"}

    def summary(self, *changed):
        return {"fallback_changed": [{"row": n, "question_id": q, "raw": r, "normalized": z}
                                     for n, q, r, z in changed]}

    def test_rows_named_with_raw_and_normalized(self):
        qb = self.summary((1, "q1", "Mr. Ace", "Mr"), (2, "q2", "Alexandra [8].\n\nMore", "Alexandra"))
        text = "\n".join(mr.fallback_section(self.summary(), qb, self.QUESTIONS, {"Q1": ["X"]}, self.SRC))
        self.assertIn("- **baseline:** 0 row(s) changed.", text)
        self.assertIn("- **ontology v2:** 2 row(s) changed.", text)
        self.assertIn('| ontology v2 | 1 | Which film, X or Mr. Ace? (`q1`) | X Lying | `"Mr. Ace"` | `"Mr"` '
                      "| 0 / 0 | 0.00 / 0.00 |", text)
        self.assertIn('`"Alexandra [8].\\n\\nMore"` | `"Alexandra"` | 0 / 1 | 0.50 / 1.00 |', text)
        self.assertIn("changed the score of 1 of these 2 row(s).", text)
        self.assertIn("gold answer and its aliases", text)

    def test_pending_without_manifest_or_questions(self):
        qb = self.summary((1, "q1", "Mr. Ace", "Mr"))
        text = "\n".join(mr.fallback_section(None, qb, None, None, self.SRC))
        self.assertIn("- **baseline:** PENDING: query manifest not committed yet.", text)
        self.assertIn("PENDING: question text and gold answers need --questions.", text)
        self.assertIn("`al.jsonl` not found", text)


def diff(mean, lo, hi):
    return {"mean": mean, "ci95": [lo, hi]}


def paired_group(n, a_only, b_only, p, em, recall, f1=None):
    return {"n": n, "outcomes": {"em_alias": {"both_right": 0, "a_only": a_only, "b_only": b_only,
                                              "both_wrong": n - a_only - b_only, "mcnemar_p": p}},
            "difference": {"em_alias": em, "f1_alias": f1 or em, "retrieval_recall": recall}}


class SupportTest(unittest.TestCase):
    def scores(self, em, recall):
        return {"overall": {"em_alias": {"mean": em}, "retrieval_recall": {"mean": recall}},
                "per_question": [row("q1", "inference", 0)]}

    def test_no_difference_shown(self):
        paired = {"groups": {"overall": paired_group(50, 5, 5, 1.0, diff(0, -0.12, 0.12), diff(-0.035, -0.09, 0.01)),
                             "inference": paired_group(13, 0, 0, 1.0, diff(0, 0, 0), diff(0, 0, 0),
                                                       f1=diff(0.05, -0.08, 0.2))},
                  "excluded": ["q46"],
                  "groups_excluding": {"overall": paired_group(49, 4, 5, 1.0, diff(0.02, -0.1, 0.12), diff(0, 0, 0))}}
        text = "\n".join(mr.support_section(self.scores(0.42, 0.945), self.scores(0.42, 0.91), paired, None))
        self.assertIn("a paired difference of 0.0 [-12.0, +12.0] points, McNemar p 1, 5 vs 5", text)
        self.assertIn("(n = 49): +2.0 [-10.0, +12.0] points", text)
        self.assertIn("do not show that the ontology changed answer accuracy in either direction", text)
        self.assertIn("Every per-type interval", text)
        self.assertIn("a retrieval loss is not shown", text)
        self.assertIn("answered 0 and ontology v2 0 of 13 right, with every gold paragraph retrieved", text)
        self.assertIn("did not make any of them answerable", text)

    def test_difference_shown(self):
        paired = {"groups": {"overall": paired_group(50, 0, 9, 0.004, diff(0.18, 0.08, 0.28), diff(0, 0, 0)),
                             "comparison": paired_group(12, 0, 5, 0.06, diff(0.4, 0.1, 0.7), diff(0, 0, 0))}}
        text = "\n".join(mr.support_section(self.scores(0.3, 1), self.scores(0.48, 1), paired, None))
        self.assertIn("outside what the interval and test attribute to chance", text)
        self.assertIn("Intervals excluding zero: comparison; each type has 12 to 12 questions.", text)

    def test_pending_without_paired(self):
        self.assertIn("PENDING", "\n".join(mr.support_section(self.scores(0.4, 1), None, None, None)))


class DocumentTest(unittest.TestCase):
    def run_main(self, tmp: Path, *extra: str) -> str:
        argv = [f"--{k}={tmp / v}" for k, v in [
            ("a-scores", "a.json"), ("b-scores", "b.json"), ("paired", "p.json"), ("a-manifest", "am.json"),
            ("b-manifest", "bm.json"), ("b-index-manifest", "bi.json"), ("graph-metrics", "g.md"),
            ("dup", "d.md"), ("notes", "n.json"), ("questions", "q.jsonl"), ("aliases", "al.jsonl"),
            ("out", "out.md")]]
        with contextlib.redirect_stdout(io.StringIO()) as out:
            mr.main(argv + list(extra))
        return out.getvalue()

    def test_pending_when_ontology_inputs_are_missing(self):
        scores = {"overall": {"n": 4}, "by_type": {}, "per_question": A_ROWS,
                  "provenance": {"results_sha256": "a" * 64}}
        for m in mr.score.METRICS:
            scores["overall"][m] = {"mean": 0.25, "ci95": [0.0, 0.75]}
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            (tmp / "a.json").write_text(json.dumps(scores), encoding="utf-8")
            printed = self.run_main(tmp)
            text = (tmp / "out.md").read_text(encoding="utf-8")
            self.assertIn("| overall | 4 | baseline | 25.0 [0.0, 75.0] |", text)
            self.assertIn("| overall | 4 | ontology v2 | PENDING |", text)
            self.assertIn("PENDING: provisional selection", text)
            self.assertTrue(printed.strip().endswith("PENDING"), printed)
            with self.assertRaises(SystemExit):
                self.run_main(tmp)  # refuses to overwrite
            with self.assertRaises(SystemExit):
                self.run_main(tmp, "--overwrite", "--require-complete")


if __name__ == "__main__":
    unittest.main()
