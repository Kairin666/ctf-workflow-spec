"""DAG execution analysis, parallel wave scheduling, trace conformance, and exporters."""

from __future__ import annotations

from collections import deque
from typing import Any, Sequence


def execution_waves(doc: dict[str, Any]) -> list[list[str]]:
    """Group workflow nodes into parallelizable topological waves (Kahn layering)."""
    nodes = [n["id"] for n in doc.get("nodes", [])]
    indeg: dict[str, int] = {nid: 0 for nid in nodes}
    adj: dict[str, list[str]] = {nid: [] for nid in nodes}
    for e in doc.get("edges", []):
        u, v = e["from"], e["to"]
        if u in adj and v in indeg:
            adj[u].append(v)
            indeg[v] += 1

    frontier = sorted(nid for nid, d in indeg.items() if d == 0)
    waves: list[list[str]] = []
    seen = 0
    while frontier:
        waves.append(frontier)
        seen += len(frontier)
        nxt: list[str] = []
        for u in frontier:
            for v in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    nxt.append(v)
        frontier = sorted(nxt)
    if seen != len(nodes):
        raise ValueError("Cannot compute waves for a cyclic graph.")
    return waves


def critical_path_length(doc: dict[str, Any]) -> int:
    """Return the number of nodes on the longest dependency chain."""
    return len(execution_waves(doc))


def verify_trace_conformance(doc: dict[str, Any], executed_node_ids: Sequence[str]) -> dict[str, Any]:
    """Check whether an observed execution order respects all DAG prerequisite edges."""
    order = {nid: idx for idx, nid in enumerate(executed_node_ids)}
    violations: list[dict[str, str]] = []
    missing_nodes: list[str] = []
    for n in doc.get("nodes", []):
        if n["id"] not in order:
            missing_nodes.append(n["id"])
    for e in doc.get("edges", []):
        u, v = e["from"], e["to"]
        if u in order and v in order and order[u] > order[v]:
            violations.append({"from": u, "to": v, "reason": f"`{v}` ran before prerequisite `{u}`"})
    return {
        "conforms": not violations and not missing_nodes,
        "violations": violations,
        "missing_nodes": missing_nodes,
        "executed_count": len(executed_node_ids),
    }


def to_dot(doc: dict[str, Any]) -> str:
    """Export workflow DAG in Graphviz DOT format."""
    lines = [f'digraph "{doc["id"]}" {{', "  rankdir=LR;", '  node [shape=box, style=rounded];']
    for n in doc.get("nodes", []):
        lbl = str(n["label"]).replace('"', "'")
        lines.append(f'  "{n["id"]}" [label="{lbl}\\n({n["kind"]})"];')
    for e in doc.get("edges", []):
        lines.append(f'  "{e["from"]}" -> "{e["to"]}";')
    lines.append("}")
    return "\n".join(lines) + "\n"


def to_markdown_checklist(doc: dict[str, Any]) -> str:
    """Export workflow DAG as an ordered execution checklist grouped by parallel waves."""
    by_id = {n["id"]: n for n in doc.get("nodes", [])}
    waves = execution_waves(doc)
    lines = [f"# {doc['title']}", "", f"Category: `{doc['category']}` · Critical Path: **{len(waves)} waves**", ""]
    for i, wave in enumerate(waves, start=1):
        lines.append(f"## Wave {i}")
        for nid in wave:
            n = by_id[nid]
            tools = ", ".join(f"`{t}`" for t in n.get("tools", []))
            lines.append(f"- [ ] **{n['label']}** (`{n['kind']}`){(' — ' + tools) if tools else ''}")
        lines.append("")
    return "\n".join(lines)
