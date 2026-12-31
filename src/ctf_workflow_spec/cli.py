"""CLI entry point for ctf-workflow-spec."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .validator import to_mermaid, validate_file


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="ctf-wf", description="Validate and export CTF solving DAG workflows.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="Validate workflow JSON file(s) or a directory.")
    p_val.add_argument("target", type=Path)

    p_exp = sub.add_parser("export", help="Export a workflow JSON to Mermaid flowchart.")
    p_exp.add_argument("target", type=Path)
    p_exp.add_argument("--format", choices=["mermaid"], default="mermaid")

    args = parser.parse_args(argv)
    if args.command == "export":
        doc = json.loads(args.target.read_text(encoding="utf-8"))
        print(to_mermaid(doc), end="")
        return 0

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
