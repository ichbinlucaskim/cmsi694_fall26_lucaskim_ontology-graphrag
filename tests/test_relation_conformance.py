"""Tests for labelled run directories in scripts/relation_conformance.py (SCRUM-34).

    python -m unittest discover -s tests

No model is called. The comparison with run_condition.run_dir_for is skipped
when lightrag is not installed.
"""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import relation_conformance as rcf  # noqa: E402

try:
    import run_condition as rc
except ImportError:  # pragma: no cover
    rc = None

# Two nodes and one conforming edge ("father" is an ontology v2 label).
GRAPHML = """<?xml version="1.0" encoding="utf-8"?>
<graphml xmlns="http://graphml.graphdrawing.org/xmlns">
  <key id="d0" for="node" attr.name="entity_id" attr.type="string"/>
  <key id="d1" for="node" attr.name="entity_type" attr.type="string"/>
  <key id="d2" for="edge" attr.name="keywords" attr.type="string"/>
  <graph edgedefault="undirected">
    <node id="A"><data key="d0">A</data><data key="d1">human</data></node>
    <node id="B"><data key="d0">B</data><data key="d1">human</data></node>
    <edge source="A" target="B"><data key="d2">father</data></edge>
  </graph>
</graphml>"""


def run_main(argv: list[str]) -> str:
    out = io.StringIO()
    with mock.patch.object(sys, "argv", ["relation_conformance.py", *argv]), contextlib.redirect_stdout(out):
        rcf.main()
    return out.getvalue()


class RunDirTest(unittest.TestCase):
    def test_paths(self):
        self.assertEqual(rcf.run_dir_for("baseline", "smoke10"), rcf.RUNS_DIR / "baseline" / "smoke10")
        self.assertEqual(rcf.run_dir_for("ontology", "study50", "v2"), rcf.RUNS_DIR / "ontology-v2" / "study50")

    @unittest.skipIf(rc is None, "lightrag not installed")
    def test_same_rule_as_run_condition(self):
        for args in [("baseline", "study50"), ("ontology", "study50", "v2"), ("ontology", "smoke10", "rep-2")]:
            self.assertEqual(rcf.run_dir_for(*args), rc.run_dir_for(*args))


class MainTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.runs = Path(tmp.name) / "runs"
        graph = self.runs / "ontology-v2" / "study50" / "lightrag" / rcf.GRAPH_FILE
        graph.parent.mkdir(parents=True)
        graph.write_text(GRAPHML, encoding="utf-8")
        patcher = mock.patch.object(rcf, "RUNS_DIR", self.runs)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_run_label(self):
        out = run_main(["--condition", "ontology", "--subset", "study50", "--run-label", "v2"])
        self.assertTrue(out.startswith("ontology-v2/study50: 1 of 1 relations conform (100.0%)"), out)

    def test_run_dir(self):
        out = run_main(["--run-dir", str(self.runs / "ontology-v2" / "study50")])
        self.assertTrue(out.startswith("ontology-v2/study50: 1 of 1 relations conform"), out)

    def test_unlabelled_directory_is_not_the_labelled_one(self):
        with self.assertRaises(SystemExit) as cm:
            run_main(["--condition", "ontology", "--subset", "study50"])
        self.assertIn(str(self.runs / "ontology" / "study50"), str(cm.exception.code))

    def test_run_dir_with_condition_is_refused(self):
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            run_main(["--run-dir", str(self.runs), "--condition", "ontology"])

    def test_missing_subset_is_refused(self):
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            run_main(["--condition", "ontology"])


if __name__ == "__main__":
    unittest.main()
