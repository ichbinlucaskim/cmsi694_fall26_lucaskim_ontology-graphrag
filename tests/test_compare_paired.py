"""Tests for scripts/compare_paired.py on a hand-built pair of score files (SCRUM-22).

    python -m unittest discover -s tests

Every expected value was worked out by hand; see the comments on the fixture.
"""

import contextlib
import io
import json
import random
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import compare_paired as cp  # noqa: E402

# (question, type, A em_alias, B em_alias). em equals em_alias except q2 in A,
# which is right only through an alias (A em 0). f1 and f1_alias equal
# em_alias except q8 in B (0.5). Retrieval recall is 1 except q3 in B (0.5).
#
# Overall, EM (aliases): both right q1 q5 = 2; A only q2 = 1;
#   B only q3 q4 q6 q7 = 4; both wrong q8 = 1.
#   McNemar: n = 5, P(X <= 1) = (1 + 5) / 32, p = 12/32 = 0.375.
# Overall, EM: q2 becomes both wrong: 2, 0, 4, 2; p = 2 * 1/16 = 0.125.
# inference (q1-q4), EM (aliases): 1, 1, 2, 0; n = 3, p = 2 * (1 + 3)/8 = 1.
# comparison (q5-q8), EM (aliases): 1, 0, 2, 1; n = 2, p = 2 * 1/4 = 0.5.
# Differences, B minus A, overall: em_alias 6/8 - 3/8 = 3/8; em 6/8 - 2/8 = 1/2;
#   f1 (6.5 - 3)/8 = 7/16; retrieval recall (7.5 - 8)/8 = -1/16.
FIXTURE = [
    ("q1", "inference", 1, 1),
    ("q2", "inference", 1, 0),
    ("q3", "inference", 0, 1),
    ("q4", "inference", 0, 1),
    ("q5", "comparison", 1, 1),
    ("q6", "comparison", 0, 1),
    ("q7", "comparison", 0, 1),
    ("q8", "comparison", 0, 0),
]


def scores(side: str) -> dict:
    rows = []
    for qid, qtype, a, b in FIXTURE:
        right = a if side == "a" else b
        f1 = 0.5 if (side, qid) == ("b", "q8") else float(right)
        rows.append({
            "question_id": qid, "type": qtype, "gold_answer": f"gold {qid}",
            "predicted_answer": f"{side} {qid}",
            "em": 0.0 if (side, qid) == ("a", "q2") else float(right), "em_alias": float(right),
            "f1": f1, "f1_alias": f1,
            "retrieval_recall": 0.5 if (side, qid) == ("b", "q3") else 1.0,
        })
    return {"subset": "fixture", "provenance": {"results_sha256": side * 64}, "per_question": rows}


class McNemarTest(unittest.TestCase):
    def test_values(self):
        self.assertEqual(cp.mcnemar_exact(0, 0), 1.0)
        self.assertEqual(cp.mcnemar_exact(1, 4), 0.375)
        self.assertEqual(cp.mcnemar_exact(4, 1), 0.375)
        self.assertEqual(cp.mcnemar_exact(0, 5), 0.0625)
        self.assertEqual(cp.mcnemar_exact(2, 2), 1.0)
        # 0 vs 10: 2 / 1024.
        self.assertEqual(cp.mcnemar_exact(0, 10), 2 / 1024)


class CompareTest(unittest.TestCase):
    def setUp(self):
        self.r = cp.compare(scores("a"), scores("b"))

    def test_outcomes(self):
        g = self.r["groups"]
        self.assertEqual(list(g), ["overall", "inference", "comparison"])
        self.assertEqual(g["overall"]["outcomes"]["em_alias"],
                         {"both_right": 2, "a_only": 1, "b_only": 4, "both_wrong": 1, "mcnemar_p": 0.375})
        self.assertEqual(g["overall"]["outcomes"]["em"],
                         {"both_right": 2, "a_only": 0, "b_only": 4, "both_wrong": 2, "mcnemar_p": 0.125})
        self.assertEqual(g["inference"]["outcomes"]["em_alias"],
                         {"both_right": 1, "a_only": 1, "b_only": 2, "both_wrong": 0, "mcnemar_p": 1.0})
        self.assertEqual(g["comparison"]["outcomes"]["em_alias"],
                         {"both_right": 1, "a_only": 0, "b_only": 2, "both_wrong": 1, "mcnemar_p": 0.5})

    def test_differences(self):
        d = self.r["groups"]["overall"]["difference"]
        expected = {"em_alias": Fraction(3, 8), "em": Fraction(1, 2), "f1": Fraction(7, 16),
                    "f1_alias": Fraction(7, 16), "retrieval_recall": Fraction(-1, 16)}
        for metric, value in expected.items():
            self.assertEqual(Fraction(d[metric]["mean"]), value, metric)
        self.assertEqual((d["em_alias"]["a_mean"], d["em_alias"]["b_mean"]), (0.375, 0.75))
        self.assertEqual(self.r["groups"]["comparison"]["difference"]["f1"]["mean"], (3.5 - 1) / 4)

    def test_bootstrap_interval(self):
        # Independent re-implementation of the documented procedure.
        diffs = [0, -1, 1, 1, 0, 1, 1, 0]
        rng = random.Random(694)
        means = sorted(sum(diffs[rng.randrange(8)] for _ in range(8)) / 8 for _ in range(1000))
        ci = self.r["groups"]["overall"]["difference"]["em_alias"]["ci95"]
        self.assertEqual(ci, [means[25], means[974]])
        self.assertLessEqual(ci[0], 0.375)
        self.assertGreaterEqual(ci[1], 0.375)

    def test_identical_runs(self):
        r = cp.compare(scores("a"), scores("a"))
        o = r["groups"]["overall"]
        self.assertEqual(o["outcomes"]["em_alias"]["mcnemar_p"], 1.0)
        self.assertEqual((o["outcomes"]["em_alias"]["a_only"], o["outcomes"]["em_alias"]["b_only"]), (0, 0))
        for metric in cp.DIFF_METRICS:
            self.assertEqual(o["difference"][metric]["ci95"], [0.0, 0.0])

    def test_exclude(self):
        r = cp.compare(scores("a"), scores("b"), exclude=["q3"])
        self.assertEqual(r["groups"]["overall"]["n"], 8)
        e = r["groups_excluding"]["overall"]
        self.assertEqual(e["n"], 7)
        # Without q3: 2, 1, 3, 1; n = 4, p = 2 * (1 + 4)/16 = 0.625.
        self.assertEqual(e["outcomes"]["em_alias"],
                         {"both_right": 2, "a_only": 1, "b_only": 3, "both_wrong": 1, "mcnemar_p": 0.625})
        self.assertEqual(r["groups_excluding"]["inference"]["n"], 3)

    def test_mismatched_questions_are_refused(self):
        b = scores("b")
        b["per_question"] = b["per_question"][:-1]
        with self.assertRaises(SystemExit):
            cp.compare(scores("a"), b)
        with self.assertRaises(SystemExit):
            cp.compare(scores("a"), scores("b"), exclude=["q9"])


class MainTest(unittest.TestCase):
    def test_writes_and_refuses_to_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            (tmp / "a.json").write_text(json.dumps(scores("a")), encoding="utf-8")
            (tmp / "b.json").write_text(json.dumps(scores("b")), encoding="utf-8")
            argv = ["--a", str(tmp / "a.json"), "--b", str(tmp / "b.json"), "--a-label", "baseline",
                    "--b-label", "ontology", "--out-json", str(tmp / "p.json"), "--out-md", str(tmp / "p.md")]
            with contextlib.redirect_stdout(io.StringIO()) as out:
                cp.main(argv)
            self.assertIn("EM (aliases): both right 2, baseline only 1, ontology only 4, both wrong 1, "
                          "McNemar p 0.3750", out.getvalue())
            report = json.loads((tmp / "p.json").read_text(encoding="utf-8"))
            self.assertEqual(report["groups"]["overall"]["outcomes"]["em_alias"]["b_only"], 4)
            md = (tmp / "p.md").read_text(encoding="utf-8")
            self.assertIn("| overall | 8 | EM (aliases) | 2 | 1 | 4 | 1 | 0.3750 |", md)
            self.assertIn("| overall | 8 | +50.0 [", md)
            with self.assertRaises(SystemExit):
                cp.main(argv)


if __name__ == "__main__":
    unittest.main()
