import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ctf_workflow_spec import (
    critical_path_length,
    execution_waves,
    to_dot,
    to_markdown_checklist,
    to_mermaid,
    validate_file,
    validate_workflow,
    verify_trace_conformance,
)


class WorkflowSpecTest(unittest.TestCase):
    def setUp(self):
        self.tdir = Path(__file__).resolve().parents[1] / "templates"

    def test_all_18_templates_are_valid(self):
        files = sorted(self.tdir.glob("*.json"))
        self.assertEqual(len(files), 18)
        for f in files:
            self.assertEqual(validate_file(f), [], msg=f"Template failed: {f.name}")

    def test_parallel_waves_and_exporters(self):
        doc = json.loads((self.tdir / "web-parallel-audit.json").read_text(encoding="utf-8"))
        waves = execution_waves(doc)
        self.assertEqual(waves[0], ["n1"])
        self.assertEqual(set(waves[1]), {"n2a", "n2b", "n2c"})
        self.assertEqual(critical_path_length(doc), 5)
        self.assertIn("digraph", to_dot(doc))
        self.assertIn("## Wave 2", to_markdown_checklist(doc))

    def test_trace_conformance(self):
        doc = json.loads((self.tdir / "web-parallel-audit.json").read_text(encoding="utf-8"))
        good = verify_trace_conformance(doc, ["n1", "n2a", "n2b", "n2c", "n3", "n4", "n5"])
        self.assertTrue(good["conforms"])
        bad = verify_trace_conformance(doc, ["n3", "n1", "n2a", "n2b", "n2c", "n4", "n5"])
        self.assertFalse(bad["conforms"])
        self.assertTrue(len(bad["violations"]) >= 1)

    def test_cycle_and_mermaid(self):
        bad = {
            "spec_version": "1.0.0",
            "id": "cyclic",
            "title": "Cyclic Test",
            "category": "web",
            "nodes": [{"id": "a", "label": "A", "kind": "recon"}, {"id": "b", "label": "B", "kind": "static"}],
            "edges": [{"from": "a", "to": "b"}, {"from": "b", "to": "a"}],
        }
        self.assertTrue(any("Cycle" in e for e in validate_workflow(bad)))
        good = {**bad, "edges": [{"from": "a", "to": "b"}]}
        self.assertIn("flowchart LR", to_mermaid(good))


if __name__ == "__main__":
    unittest.main()
