import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ctf_workflow_spec import to_mermaid, validate_file, validate_workflow


class WorkflowSpecTest(unittest.TestCase):
    def test_all_templates_are_valid(self):
        tdir = Path(__file__).resolve().parents[1] / "templates"
        files = sorted(tdir.glob("*.json"))
        self.assertEqual(len(files), 12)
        for f in files:
            self.assertEqual(validate_file(f), [], msg=f"Template failed: {f.name}")

    def test_cycle_is_rejected(self):
        bad = {
            "spec_version": "1.0.0",
            "id": "cyclic",
            "title": "Cyclic Test",
            "category": "web",
            "nodes": [
                {"id": "a", "label": "A", "kind": "recon"},
                {"id": "b", "label": "B", "kind": "static"},
            ],
            "edges": [{"from": "a", "to": "b"}, {"from": "b", "to": "a"}],
        }
        errs = validate_workflow(bad)
        self.assertTrue(any("Cycle" in e for e in errs))

    def test_mermaid_export(self):
        doc = {
            "spec_version": "1.0.0",
            "id": "simple",
            "title": "Simple",
            "category": "crypto",
            "nodes": [
                {"id": "a", "label": "Parse", "kind": "recon"},
                {"id": "b", "label": "Solve", "kind": "exploit"},
            ],
            "edges": [{"from": "a", "to": "b"}],
        }
        m = to_mermaid(doc)
        self.assertIn("flowchart LR", m)
        self.assertIn("a --> b", m)


if __name__ == "__main__":
    unittest.main()
