"""Deterministic pairwise lineage and provenance assessment for findings.

This module evaluates only explicit, caller-supplied Domain snapshots. It does
not acquire ancestors, establish empirical method independence, classify
freshness, resolve analytical conflicts, aggregate confidence, or perform I/O.
A caller attestation that a graph closure is complete is not independent proof
of that completeness. Without positive shared-lineage evidence or a separately
validated method-pair independence result, the disposition remains UNKNOWN.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, TypeAlias

from mt5_human.domain.analysis.analysis_conflicts import assess_same_scope_conflict
from mt5_human.domain.analysis.finding import (
    AnalysisFinding,
    AnalysisScopeIdentity,
    EvidenceIdentity,
    FindingIdentity,
    MeasureReference,
    TargetClaimIdentity,
)
from mt5_human.domain.market_data.data_freshness import FreshnessAssessment
from mt5_human.domain.market_data.temporal import intervals_overlap

FindingKey: TypeAlias = tuple[str, str]
MeasureKey: TypeAlias = tuple[str, str]
PairwiseDisposition = Literal["dependent", "unknown"]
DependencyReasonCode = Literal[
    "SHARED_PRIMARY_ORIGIN",
    "SHARED_DERIVATION",
    "OVERLAPPING_SOURCE_RECORDS",
    "OVERLAPPING_SERIES_INTERVAL",
    "COMMON_CAUSAL_INPUT",
    "INPUT_STALE",
    "SAME_SCOPE_CONFLICT_UNRESOLVED",
    "LINEAGE_MISSING_SOURCE",
    "LINEAGE_MISSING_SERIES_IDENTITY",
    "LINEAGE_MISSING_SERIES_VERSION",
    "LINEAGE_MISSING_REFERENCE_INTERVAL",
    "LINEAGE_MISSING_METHOD_VERSION",
    "LINEAGE_MISSING_MEASURE_VERSION",
    "LINEAGE_MISSING_PARAMETERS",
    "LINEAGE_INCOMPLETE_PARENT",
    "LINEAGE_CYCLE_OR_DANGLING_REFERENCE",
    "INDEPENDENCE_VALIDATION_INSUFFICIENT",
    "LINEAGE_DUPLICATE_IDENTITY",
    "LINEAGE_PROVENANCE_INCONSISTENT",
]
_DEPENDENT_CODES = frozenset(
    {
        "SHARED_PRIMARY_ORIGIN",
        "SHARED_DERIVATION",
        "OVERLAPPING_SOURCE_RECORDS",
        "OVERLAPPING_SERIES_INTERVAL",
        "COMMON_CAUSAL_INPUT",
    }
)


@dataclass(frozen=True, slots=True)
class LineageIssue:
    """One deterministic structural defect in a supplied lineage snapshot."""

    code: str
    subject: str
    related: str | None = None


@dataclass(frozen=True, slots=True)
class DependencyReasonEvidence:
    """Evidence references and input-field paths for exactly one reason code."""

    reason_code: DependencyReasonCode
    evidence_references: tuple[EvidenceIdentity, ...]
    input_field_paths: tuple[str, ...]

    def __post_init__(self) -> None:
        if not isinstance(self.evidence_references, tuple):
            raise TypeError("evidence_references must be a tuple")
        if not isinstance(self.input_field_paths, tuple):
            raise TypeError("input_field_paths must be a tuple")
        if any(not isinstance(item, EvidenceIdentity) for item in self.evidence_references):
            raise TypeError("every evidence reference must be an EvidenceIdentity")
        if any(not isinstance(path, str) or not path.strip() for path in self.input_field_paths):
            raise ValueError("input field paths must be non-empty strings")
        if not self.evidence_references and not self.input_field_paths:
            raise ValueError("reason evidence must identify evidence or an input field")
        if len(self.evidence_references) != len(set(self.evidence_references)):
            raise ValueError("reason evidence references must be unique")
        if len(self.input_field_paths) != len(set(self.input_field_paths)):
            raise ValueError("reason evidence paths must be unique")


@dataclass(frozen=True, slots=True)
class PairwiseDependencyAssessment:
    """Domain-owned pairwise disposition, before Application Contract mapping."""

    left_finding: FindingIdentity
    right_finding: FindingIdentity
    comparison_scope: AnalysisScopeIdentity
    target_claim: TargetClaimIdentity
    disposition: PairwiseDisposition
    reason_codes: tuple[DependencyReasonCode, ...]
    reason_evidence: tuple[DependencyReasonEvidence, ...]

    def __post_init__(self) -> None:
        if not isinstance(self.left_finding, FindingIdentity):
            raise TypeError("left_finding must be a FindingIdentity")
        if not isinstance(self.right_finding, FindingIdentity):
            raise TypeError("right_finding must be a FindingIdentity")
        if not isinstance(self.comparison_scope, AnalysisScopeIdentity):
            raise TypeError("comparison_scope must be an AnalysisScopeIdentity")
        if not isinstance(self.target_claim, TargetClaimIdentity):
            raise TypeError("target_claim must be a TargetClaimIdentity")
        if not isinstance(self.reason_codes, tuple):
            raise TypeError("reason_codes must be a tuple")
        if not isinstance(self.reason_evidence, tuple):
            raise TypeError("reason_evidence must be a tuple")
        if any(not isinstance(item, DependencyReasonEvidence) for item in self.reason_evidence):
            raise TypeError("every reason evidence item must be DependencyReasonEvidence")
        if self.left_finding == self.right_finding:
            raise ValueError("a finding cannot be compared with itself")
        if self.disposition not in ("dependent", "unknown"):
            raise ValueError("unsupported Domain pairwise disposition")
        if not self.reason_codes:
            raise ValueError("pairwise assessments require at least one reason code")
        if len(self.reason_codes) != len(set(self.reason_codes)):
            raise ValueError("dependency reason codes must be unique")
        evidence_codes = tuple(item.reason_code for item in self.reason_evidence)
        if len(evidence_codes) != len(set(evidence_codes)):
            raise ValueError("each reason code must have exactly one evidence record")
        if set(evidence_codes) != set(self.reason_codes):
            raise ValueError("reason evidence must cover every reason code")
        has_dependency = bool(_DEPENDENT_CODES.intersection(self.reason_codes))
        if self.disposition == "dependent" and not has_dependency:
            raise ValueError("dependent disposition requires positive shared-lineage evidence")
        if self.disposition == "unknown" and has_dependency:
            raise ValueError("positive shared-lineage evidence cannot be marked unknown")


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


def _finding_key(finding: AnalysisFinding) -> FindingKey:
    return (finding.identity.finding_id, finding.identity.finding_revision)


def _measure_key(measure: MeasureReference) -> MeasureKey:
    return (measure.measure_id, measure.measure_version)


def _format_key(key: tuple[str, str]) -> str:
    return f"{key[0]}@{key[1]}"


def _cycle_edges(
    graph: dict[tuple[str, str], tuple[tuple[str, str], ...]],
) -> tuple[tuple[tuple[str, str], tuple[str, str]], ...]:
    """Find DFS back-edges iteratively, without recursion-depth limits."""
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
    """Return structural issues in a caller-supplied finding/measure snapshot.

    References resolve only by exact immutable identity and revision. When the
    caller does not attest closure completeness, absent references are marked
    unresolved rather than dangling. The attestation itself is not verified.
    """
    if not isinstance(findings, tuple):
        raise TypeError("findings must be a tuple")
    if type(closure_complete) is not bool:
        raise TypeError("closure_complete must be a bool")
    if any(not isinstance(item, AnalysisFinding) for item in findings):
        raise TypeError("every graph node must be an AnalysisFinding")

    issues: list[LineageIssue] = []
    if not closure_complete:
        issues.append(LineageIssue("INCOMPLETE_GRAPH_SNAPSHOT", "finding-and-measure-closure"))

    finding_nodes: dict[FindingKey, AnalysisFinding] = {}
    finding_ids: dict[str, set[str]] = {}
    for finding in findings:
        key = _finding_key(finding)
        finding_ids.setdefault(key[0], set()).add(key[1])
        if key in finding_nodes:
            issues.append(LineageIssue("DUPLICATE_FINDING_IDENTITY", _format_key(key)))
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
                issues.append(LineageIssue("FINDING_REVISION_MISMATCH", _format_key(key), _format_key(parent_key)))
            elif closure_complete:
                issues.append(LineageIssue("DANGLING_PARENT_FINDING", _format_key(key), _format_key(parent_key)))
            else:
                issues.append(LineageIssue("UNRESOLVED_PARENT_FINDING", _format_key(key), _format_key(parent_key)))
        finding_graph[key] = tuple(resolved)

    for source, target in _cycle_edges(finding_graph):
        issues.append(LineageIssue("FINDING_LINEAGE_CYCLE", _format_key(source), _format_key(target)))

    measure_nodes: dict[MeasureKey, MeasureReference] = {}
    measure_ids: dict[str, set[str]] = {}
    for finding in finding_nodes.values():
        for measure in finding.measures:
            key = _measure_key(measure)
            measure_ids.setdefault(key[0], set()).add(key[1])
            existing = measure_nodes.get(key)
            if existing is not None and existing != measure:
                issues.append(LineageIssue("CONFLICTING_MEASURE_DEFINITION", _format_key(key)))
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
                issues.append(LineageIssue("MEASURE_REVISION_MISMATCH", _format_key(key), _format_key(upstream_key)))
            elif closure_complete:
                issues.append(LineageIssue("DANGLING_UPSTREAM_MEASURE", _format_key(key), _format_key(upstream_key)))
            else:
                issues.append(LineageIssue("UNRESOLVED_UPSTREAM_MEASURE", _format_key(key), _format_key(upstream_key)))
        measure_graph[key] = tuple(resolved_refs)

    for source, target in _cycle_edges(measure_graph):
        issues.append(LineageIssue("MEASURE_LINEAGE_CYCLE", _format_key(source), _format_key(target)))

    return tuple(sorted(set(issues), key=lambda issue: (issue.code, issue.subject, issue.related or "")))


def _ancestor_closure(
    root: FindingKey,
    nodes: dict[FindingKey, AnalysisFinding],
) -> set[FindingKey]:
    """Return root plus all resolvable parent ancestors."""
    reached: set[FindingKey] = set()
    pending = [root]
    while pending:
        key = pending.pop()
        if key in reached:
            continue
        reached.add(key)
        finding = nodes.get(key)
        if finding is not None:
            pending.extend(
                (parent.finding_id, parent.finding_revision)
                for parent in finding.parent_findings
            )
    return reached


def _measure_closure(
    finding: AnalysisFinding,
    measure_nodes: dict[MeasureKey, MeasureReference],
) -> set[MeasureKey]:
    """Return direct measures and all resolvable upstream measure revisions."""
    reached: set[MeasureKey] = set()
    pending = [_measure_key(item) for item in finding.measures]
    while pending:
        key = pending.pop()
        if key in reached:
            continue
        reached.add(key)
        measure = measure_nodes.get(key)
        if measure is not None:
            pending.extend(
                (item.measure_id, item.measure_version)
                for item in measure.upstream_measures
            )
    return reached


def _reason_from_issue(code: str) -> DependencyReasonCode:
    if code == "DUPLICATE_FINDING_IDENTITY":
        return "LINEAGE_DUPLICATE_IDENTITY"
    if code == "CONFLICTING_MEASURE_DEFINITION":
        return "LINEAGE_PROVENANCE_INCONSISTENT"
    if code in ("INCOMPLETE_GRAPH_SNAPSHOT", "UNRESOLVED_PARENT_FINDING"):
        return "LINEAGE_INCOMPLETE_PARENT"
    if code == "UNRESOLVED_UPSTREAM_MEASURE":
        return "LINEAGE_MISSING_MEASURE_VERSION"
    return "LINEAGE_CYCLE_OR_DANGLING_REFERENCE"


def assess_pairwise_dependency(
    left: AnalysisFinding,
    right: AnalysisFinding,
    *,
    findings: tuple[AnalysisFinding, ...],
    closure_complete: bool,
    freshness_assessments: tuple[tuple[FindingIdentity, FreshnessAssessment], ...] = (),
) -> PairwiseDependencyAssessment | None:
    """Assess one exact-scope pair; return None when target/scope differ.

    The supplied snapshot must contain both findings and all reachable
    ancestors/measures. Exact shared observations/evidence, source records,
    finding ancestry, measure ancestry, or overlapping intervals on the same
    complete PriceSeriesIdentity are positive dependence evidence.

    Different or disjoint series intervals are not evidence of independence.
    This policy has no method-pair validation evidence and therefore never
    emits INDEPENDENT. Freshness and conflict eligibility are not assessed
    because authoritative acquisition and freshness trust remain outside Domain.
    Same-scope assertion conflicts are independently classified; unresolved or
    opposing assertions are recorded as an aggregation-blocking reason.
    """
    if not isinstance(left, AnalysisFinding) or not isinstance(right, AnalysisFinding):
        raise TypeError("left and right must be AnalysisFinding values")
    if not isinstance(findings, tuple):
        raise TypeError("findings must be a tuple")
    if type(closure_complete) is not bool:
        raise TypeError("closure_complete must be a bool")
    if not isinstance(freshness_assessments, tuple):
        raise TypeError("freshness_assessments must be a tuple")
    if left.identity == right.identity:
        raise ValueError("a finding cannot be compared with itself")
    if left.target_claim != right.target_claim or left.scope != right.scope:
        return None

    ordered = tuple(sorted((left, right), key=lambda item: _finding_key(item)))
    left, right = ordered
    nodes: dict[FindingKey, AnalysisFinding] = {}
    original_nodes: dict[FindingKey, list[AnalysisFinding]] = {}
    for item in findings:
        if not isinstance(item, AnalysisFinding):
            raise TypeError("every graph node must be an AnalysisFinding")
        key = _finding_key(item)
        original_nodes.setdefault(key, []).append(item)
        if key not in nodes:
            nodes[key] = item
    for item in (left, right):
        if _finding_key(item) not in nodes:
            raise ValueError("findings snapshot must contain both compared findings")
        if nodes[_finding_key(item)] != item:
            raise ValueError("snapshot finding identity conflicts with compared value")

    reasons: dict[str, dict[str, set[object]]] = {}

    def add_reason(
        code: DependencyReasonCode,
        *,
        paths: tuple[str, ...] = (),
        evidence: tuple[EvidenceIdentity, ...] = (),
    ) -> None:
        bucket = reasons.setdefault(code, {"paths": set(), "evidence": set()})
        bucket["paths"].update(paths)
        bucket["evidence"].update(evidence)

    left_key, right_key = _finding_key(left), _finding_key(right)
    compared_keys = {left_key, right_key}
    freshness_by_key: dict[FindingKey, FreshnessAssessment] = {}
    for item in freshness_assessments:
        if not isinstance(item, tuple) or len(item) != 2:
            raise TypeError("each freshness assessment entry must be a two-item tuple")
        finding_identity, assessment = item
        if not isinstance(finding_identity, FindingIdentity):
            raise TypeError("freshness assessment keys must be FindingIdentity values")
        if not isinstance(assessment, FreshnessAssessment):
            raise TypeError("freshness assessment values must be FreshnessAssessment values")
        key = (finding_identity.finding_id, finding_identity.finding_revision)
        if key not in compared_keys:
            raise ValueError("freshness assessments may only reference the compared findings")
        if key in freshness_by_key:
            raise ValueError("each compared finding may have only one freshness assessment")
        freshness_by_key[key] = assessment

    freshness_uncertainty_paths: set[str] = set()
    for key, assessment in freshness_by_key.items():
        freshness_path = f"freshness[{_format_key(key)}]"
        if assessment.status in ("stale", "expired"):
            add_reason(
                "INPUT_STALE",
                paths=(
                    f"{freshness_path}.status@{assessment.status}",
                    f"{freshness_path}.reason_code@{assessment.reason_code}",
                    f"{freshness_path}.observed_at",
                    f"{freshness_path}.reference_at",
                    f"{freshness_path}.policy.policy_id@{assessment.policy.policy_id}",
                    f"{freshness_path}.policy.policy_version@{assessment.policy.policy_version}",
                ),
            )
        elif assessment.status == "unknown":
            freshness_uncertainty_paths.update(
                (
                    f"{freshness_path}.status@{assessment.status}",
                    f"{freshness_path}.reason_code@{assessment.reason_code}",
                    f"{freshness_path}.observed_at",
                    f"{freshness_path}.reference_at",
                )
            )

    conflict_assessment = assess_same_scope_conflict(
        left,
        right,
        freshness_assessments=freshness_assessments,
    )
    if conflict_assessment is not None and conflict_assessment.status in (
        "conflict",
        "unresolved",
    ):
        add_reason(
            "SAME_SCOPE_CONFLICT_UNRESOLVED",
            paths=(
                f"same_scope_conflict.status@{conflict_assessment.status}",
                f"same_scope_conflict.reason_code@{conflict_assessment.reason_code}",
                *conflict_assessment.input_field_paths,
            ),
            evidence=conflict_assessment.evidence_references,
        )

    left_prefix = f"findings[{_format_key(left_key)}].provenance"
    right_prefix = f"findings[{_format_key(right_key)}].provenance"

    left_observations = {
        (item.observation_kind, item.observation_id, item.observation_revision): item
        for item in left.provenance.source_observations
    }
    right_observations = {
        (item.observation_kind, item.observation_id, item.observation_revision): item
        for item in right.provenance.source_observations
    }
    shared_observations = set(left_observations).intersection(right_observations)
    if shared_observations:
        add_reason(
            "SHARED_PRIMARY_ORIGIN",
            paths=(
                f"{left_prefix}.source_observations",
                f"{right_prefix}.source_observations",
            ),
        )

    left_evidence = {
        (item.evidence_kind, item.evidence_id, item.evidence_revision): item
        for item in left.provenance.evidence_references
    }
    right_evidence = {
        (item.evidence_kind, item.evidence_id, item.evidence_revision): item
        for item in right.provenance.evidence_references
    }
    shared_evidence_keys = set(left_evidence).intersection(right_evidence)
    if shared_evidence_keys:
        add_reason(
            "SHARED_PRIMARY_ORIGIN",
            paths=(
                f"{left_prefix}.evidence_references",
                f"{right_prefix}.evidence_references",
            ),
            evidence=tuple(left_evidence[key] for key in shared_evidence_keys),
        )

    shared_records = set(left.provenance.source_records).intersection(right.provenance.source_records)
    if shared_records:
        add_reason(
            "OVERLAPPING_SOURCE_RECORDS",
            paths=(
                f"{left_prefix}.source_records",
                f"{right_prefix}.source_records",
            ),
        )

    left_ancestors = _ancestor_closure(left_key, nodes)
    right_ancestors = _ancestor_closure(right_key, nodes)
    duplicate_finding_keys = {
        key for key, items in original_nodes.items() if len(items) > 1
    }
    shared_ancestors = (
        left_ancestors.intersection(right_ancestors)
        .intersection(nodes)
        .difference(duplicate_finding_keys)
    )
    relevant_keys = left_ancestors.union(right_ancestors)
    relevant_findings = tuple(
        item
        for key in sorted(relevant_keys)
        for item in original_nodes.get(key, ())
    )
    if shared_ancestors:
        add_reason(
            "SHARED_DERIVATION",
            paths=(
                f"findings[{_format_key(left_key)}].parent_findings",
                f"findings[{_format_key(right_key)}].parent_findings",
            ),
        )

    measure_nodes: dict[MeasureKey, MeasureReference] = {}
    conflicting_measure_keys: set[MeasureKey] = set()
    for item in relevant_findings:
        for measure in item.measures:
            key = _measure_key(measure)
            existing = measure_nodes.get(key)
            if existing is not None and existing != measure:
                conflicting_measure_keys.add(key)
            else:
                measure_nodes[key] = measure
    shared_measures = (
        _measure_closure(left, measure_nodes)
        .intersection(_measure_closure(right, measure_nodes))
        .intersection(measure_nodes)
        .difference(conflicting_measure_keys)
    )
    if shared_measures:
        add_reason(
            "SHARED_DERIVATION",
            paths=(
                f"findings[{_format_key(left_key)}].measures",
                f"findings[{_format_key(right_key)}].measures",
            ),
        )

    left_interval = left.provenance.temporal.reference_interval
    right_interval = right.provenance.temporal.reference_interval
    if left_interval is not None and right_interval is not None:
        right_series = set(right.provenance.input_series)
        shared_series = set(left.provenance.input_series).intersection(right_series)
        if shared_series and intervals_overlap(left_interval.interval, right_interval.interval):
            add_reason(
                "OVERLAPPING_SERIES_INTERVAL",
                paths=(
                    f"{left_prefix}.input_series",
                    f"{right_prefix}.input_series",
                    f"{left_prefix}.temporal.reference_interval",
                    f"{right_prefix}.temporal.reference_interval",
                ),
            )

    issues = validate_lineage_graph(
        relevant_findings,
        closure_complete=closure_complete,
    )
    for issue in issues:
        code = _reason_from_issue(issue.code)
        add_reason(
            code,
            paths=(
                f"lineage_graph.{issue.code}:{issue.subject}"
                + (f"->{issue.related}" if issue.related else ""),
            ),
        )

    dependent = bool(_DEPENDENT_CODES.intersection(reasons))
    if not dependent or freshness_uncertainty_paths:
        add_reason(
            "INDEPENDENCE_VALIDATION_INSUFFICIENT",
            paths=tuple(
                sorted(
                    {
                        f"findings[{_format_key(left_key)}].method",
                        f"findings[{_format_key(right_key)}].method",
                    }.union(freshness_uncertainty_paths)
                )
            ),
        )

    reason_codes = tuple(sorted(reasons))
    reason_evidence = tuple(
        DependencyReasonEvidence(
            reason_code=code,  # type: ignore[arg-type]
            evidence_references=tuple(sorted(reasons[code]["evidence"], key=lambda item: (
                item.evidence_kind, item.evidence_id, item.evidence_revision,
                item.field_reference or "",
            ))),  # type: ignore[arg-type]
            input_field_paths=tuple(sorted(reasons[code]["paths"])),  # type: ignore[arg-type]
        )
        for code in reason_codes
    )
    return PairwiseDependencyAssessment(
        left_finding=left.identity,
        right_finding=right.identity,
        comparison_scope=left.scope,
        target_claim=left.target_claim,
        disposition="dependent" if dependent else "unknown",
        reason_codes=reason_codes,  # type: ignore[arg-type]
        reason_evidence=reason_evidence,
    )
