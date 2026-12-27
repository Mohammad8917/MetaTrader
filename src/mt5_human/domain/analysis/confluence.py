"""Deterministic lineage-graph integrity checks for analysis findings.

This module validates explicit, caller-supplied Domain lineage snapshots. It
does not acquire missing ancestors, infer independence, classify stale data or
resolve analytical conflicts. Callers must provide the complete reachable
finding closure; absent references are reported, never silently ignored.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, TypeAlias

from mt5_human.domain.analysis.finding import AnalysisFinding, MeasureReference

FindingKey: TypeAlias = tuple[str, str]
MeasureKey: TypeAlias = tuple[str, str]
LineageIssueCode = Literal[
    "DUPLICATE_FINDING_IDENTITY",
    "DANGLING_PARENT_FINDING",
    "UNRESOLVED_PARENT_FINDING",
    "FINDING_REVISION_MISMATCH",
    "INCOMPLETE_GRAPH_SNAPSHOT",
    "FINDING_LINEAGE_CYCLE",
    "CONFLICTING_MEASURE_DEFINITION",
    "DANGLING_UPSTREAM_MEASURE",
    "UNRESOLVED_UPSTREAM_MEASURE",
    "MEASURE_REVISION_MISMATCH",
    "MEASURE_LINEAGE_CYCLE",
]


@dataclass(frozen=True, slots=True)
class LineageIssue:
    """One deterministic structural defect in a supplied lineage snapshot."""

    code: LineageIssueCode
    subject: str
    related: str | None = None


def _finding_key(finding: AnalysisFinding) -> FindingKey:
    return (finding.identity.finding_id, finding.identity.finding_revision)


def _measure_key(measure: MeasureReference) -> MeasureKey:
    return (measure.measure_id, measure.measure_version)


def _format_key(key: tuple[str, str]) -> str:
    return f"{key[0]}@{key[1]}"


def _cycle_edges(
    graph: dict[tuple[str, str], tuple[tuple[str, str], ...]],
) -> tuple[tuple[tuple[str, str], tuple[str, str]], ...]:
    """Find back-edges using iterative DFS, avoiding recursion-depth limits."""
    visited: set[tuple[str, str]] = set()
    active: set[tuple[str, str]] = set()
    cycles: set[tuple[tuple[str, str], tuple[str, str]]] = set()

    for root in graph:
        if root in visited:
            continue
        stack: list[tuple[tuple[str, str], int]] = [(root, 0)]
        active.add(root)
        while stack:
            node, index = stack[-1]
            neighbors = graph.get(node, ())
            if index >= len(neighbors):
                stack.pop()
                active.remove(node)
                visited.add(node)
                continue
            neighbor = neighbors[index]
            stack[-1] = (node, index + 1)
            if neighbor in active:
                cycles.add((node, neighbor))
            elif neighbor not in visited:
                active.add(neighbor)
                stack.append((neighbor, 0))

    return tuple(sorted(cycles))


def validate_lineage_graph(
    findings: tuple[AnalysisFinding, ...],
    *,
    closure_complete: bool,
) -> tuple[LineageIssue, ...]:
    """Return all detectable structural issues in a closed finding snapshot.

    Callers must explicitly attest whether the tuple contains every finding
    reachable through parent references. With an incomplete snapshot, absent
    references are unresolved, not dangling. Parent and upstream-measure
    references resolve by exact identity and revision. A same-ID/different-
    revision node is a revision mismatch, not a successful resolution.
    Repeated identical measure definitions are allowed because multiple
    findings may legitimately consume one canonical measure;
    conflicting definitions under the same measure identity are not.
    """
    if not isinstance(findings, tuple):
        raise TypeError("findings must be a tuple")
    if type(closure_complete) is not bool:
        raise TypeError("closure_complete must be a bool")
    if any(not isinstance(item, AnalysisFinding) for item in findings):
        raise TypeError("every graph node must be an AnalysisFinding")

    issues: list[LineageIssue] = []
    if not closure_complete:
        issues.append(
            LineageIssue("INCOMPLETE_GRAPH_SNAPSHOT", "finding-and-measure-closure")
        )
    finding_nodes: dict[FindingKey, AnalysisFinding] = {}
    finding_ids: dict[str, set[str]] = {}
    for finding in findings:
        key = _finding_key(finding)
        finding_ids.setdefault(key[0], set()).add(key[1])
        if key in finding_nodes:
            issues.append(
                LineageIssue("DUPLICATE_FINDING_IDENTITY", _format_key(key))
            )
        else:
            finding_nodes[key] = finding

    finding_graph: dict[FindingKey, tuple[FindingKey, ...]] = {}
    for key, finding in finding_nodes.items():
        resolved: list[FindingKey] = []
        for parent in finding.parent_findings:
            parent_key = (parent.finding_id, parent.finding_revision)
            if parent_key in finding_nodes:
                resolved.append(parent_key)
            elif parent.finding_id in finding_ids:
                issues.append(
                    LineageIssue(
                        "FINDING_REVISION_MISMATCH",
                        _format_key(key),
                        _format_key(parent_key),
                    )
                )
            elif closure_complete:
                issues.append(
                    LineageIssue(
                        "DANGLING_PARENT_FINDING",
                        _format_key(key),
                        _format_key(parent_key),
                    )
                )
            else:
                issues.append(
                    LineageIssue(
                        "UNRESOLVED_PARENT_FINDING",
                        _format_key(key),
                        _format_key(parent_key),
                    )
                )
        finding_graph[key] = tuple(resolved)

    for source, target in _cycle_edges(finding_graph):
        issues.append(
            LineageIssue(
                "FINDING_LINEAGE_CYCLE", _format_key(source), _format_key(target)
            )
        )

    measure_nodes: dict[MeasureKey, MeasureReference] = {}
    measure_ids: dict[str, set[str]] = {}
    for finding in finding_nodes.values():
        for measure in finding.measures:
            key = _measure_key(measure)
            measure_ids.setdefault(key[0], set()).add(key[1])
            existing = measure_nodes.get(key)
            if existing is not None and existing != measure:
                issues.append(
                    LineageIssue("CONFLICTING_MEASURE_DEFINITION", _format_key(key))
                )
            else:
                measure_nodes[key] = measure

    measure_graph: dict[MeasureKey, tuple[MeasureKey, ...]] = {}
    for key, measure in measure_nodes.items():
        resolved_refs: list[MeasureKey] = []
        for upstream in measure.upstream_measures:
            upstream_key = (upstream.measure_id, upstream.measure_version)
            if upstream_key in measure_nodes:
                resolved_refs.append(upstream_key)
            elif upstream.measure_id in measure_ids:
                issues.append(
                    LineageIssue(
                        "MEASURE_REVISION_MISMATCH",
                        _format_key(key),
                        _format_key(upstream_key),
                    )
                )
            elif closure_complete:
                issues.append(
                    LineageIssue(
                        "DANGLING_UPSTREAM_MEASURE",
                        _format_key(key),
                        _format_key(upstream_key),
                    )
                )
            else:
                issues.append(
                    LineageIssue(
                        "UNRESOLVED_UPSTREAM_MEASURE",
                        _format_key(key),
                        _format_key(upstream_key),
                    )
                )
        measure_graph[key] = tuple(resolved_refs)

    for source, target in _cycle_edges(measure_graph):
        issues.append(
            LineageIssue(
                "MEASURE_LINEAGE_CYCLE", _format_key(source), _format_key(target)
            )
        )

    return tuple(sorted(
        set(issues),
        key=lambda issue: (issue.code, issue.subject, issue.related or ""),
    ))
