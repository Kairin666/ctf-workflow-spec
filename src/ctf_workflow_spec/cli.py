"""CLI entry point for ctf-workflow-spec v0.2.0."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .engine import execution_waves, to_dot, to_markdown_checklist, verify_trace_conformance
from .validator import to_mermaid, validate_file


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="ctf-wf", description="Validate, analyze, and export CTF solving DAG workflows.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="Validate workflow JSON file(s) or a directory.")
    p_val.add_argument("target", type=Path)

    p_exp = sub.add_parser("export", help="Export a workflow JSON to Mermaid, DOT, or Markdown.")
    p_exp.add_argument("target", type=Path)
    p_exp.add_argument("--format", choices=["mermaid", "dot", "markdown"], default="mermaid")

    p_plan = sub.add_parser("plan", help="Show parallel execution waves for a workflow DAG.")
    p_plan.add_argument("target", type=Path)

    p_chk = sub.add_parser("verify-trace", help="Verify an executed step sequence against DAG edges.")
    p_chk.add_argument("target", type=Path)
    p_chk.add_argument("sequence", help="Comma-separated executed node IDs.")

    args = parser.parse_args(argv)
    if args.command == "export":
        doc = json.loads(args.target.read_text(encoding="utf-8"))
        if args.format == "dot":
            print(to_dot(doc), end="")
        elif args.format == "markdown":
            print(to_markdown_checklist(doc), end="")
        else:
            print(to_mermaid(doc), end="")
        return 0
    if args.command == "plan":
        doc = json.loads(args.target.read_text(encoding="utf-8"))
        waves = execution_waves(doc)
        print(json.dumps({"id": doc["id"], "critical_path_waves": len(waves), "waves": waves}, indent=2))
        return 0
    if args.command == "verify-trace":
        doc = json.loads(args.target.read_text(encoding="utf-8"))
        seq = [x.strip() for x in args.sequence.split(",") if x.strip()]
        res = verify_trace_conformance(doc, seq)
        print(json.dumps(res, indent=2))
        return 0 if res["conforms"] else 2

    files = [args.target] if args.target.is_file() else sorted(args.target.glob("*.json"))
    failed = 0
    for f in files:
        errs = validate_file(f)
        if errs:
            failed += 1
            print(f"FAIL {f.name}:")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"OK   {f.name}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
