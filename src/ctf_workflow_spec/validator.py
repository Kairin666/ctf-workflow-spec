"""Structural and DAG validation for CTF workflow specifications."""

from __future__ import annotations

import json
from collections import deque
from pathlib import Path
from typing import Any

VALID_CATEGORIES = {"web", "pwn", "reverse", "crypto", "forensics", "misc", "web3", "mobile"}
VALID_KINDS = {"recon", "static", "dynamic", "exploit", "verify", "report", "artifact"}


def validate_workflow(doc: dict[str, Any]) -> list[str]:
    """Return a list of validation error strings (empty list means valid)."""
    errors: list[str] = []
    for req in ("spec_version", "id", "title", "category", "nodes", "edges"):
        if req not in doc:
            errors.append(f"Missing required field `{req}`.")
    if errors:
        return errors

    if doc["spec_version"] != "1.0.0":
        errors.append(f"Unsupported spec_version `{doc['spec_version']}` (expected 1.0.0).")
    if doc["category"] not in VALID_CATEGORIES:
        errors.append(f"Invalid category `{doc['category']}`.")

    nodes = doc["nodes"]
    edges = doc["edges"]
    if not isinstance(nodes, list) or len(nodes) < 2:
        errors.append("`nodes` must be an array with at least 2 nodes.")
        return errors

    node_ids: set[str] = set()
    for n in nodes:
        nid = str(n.get("id") or "")
        if not nid:
            errors.append("Node missing `id`.")
            continue
        if nid in node_ids:
            errors.append(f"Duplicate node id `{nid}`.")
        node_ids.add(nid)
        if not n.get("label"):
            errors.append(f"Node `{nid}` missing `label`.")
        if n.get("kind") not in VALID_KINDS:
            errors.append(f"Node `{nid}` has invalid kind `{n.get('kind')}`.")

    adj: dict[str, list[str]] = {nid: [] for nid in node_ids}
    indeg: dict[str, int] = {nid: 0 for nid in node_ids}
    for e in edges:
        src, dst = str(e.get("from") or ""), str(e.get("to") or "")
        if src not in node_ids or dst not in node_ids:
            errors.append(f"Dangling edge `{src} -> {dst}`.")
            continue
        if src == dst:
            errors.append(f"Self-loop detected on `{src}`.")
            continue
        adj[src].append(dst)
        indeg[dst] += 1

    # Kahn topological sort for cycle detection
    q = deque([nid for nid, d in indeg.items() if d == 0])
    visited = 0
    while q:
        u = q.popleft()
        visited += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    if visited != len(node_ids):
        errors.append("Cycle detected in workflow DAG.")

    return errors


def to_mermaid(doc: dict[str, Any]) -> str:
    """Render a workflow DAG as a Mermaid flowchart."""
    lines = ["flowchart LR"]
    for n in doc.get("nodes", []):
        safe_label = str(n["label"]).replace('"', "'")
        lines.append(f'    {n["id"]}["{safe_label} ({n["kind"]})"]')
    for e in doc.get("edges", []):
        cond = f'|"{e["condition"]}"|' if e.get("condition") else ""
        lines.append(f'    {e["from"]} -->{cond} {e["to"]}')
    return "\n".join(lines) + "\n"


def validate_file(path: str | Path) -> list[str]:
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    return validate_workflow(doc)
