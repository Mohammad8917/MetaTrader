"""Pure domain classification of explicit same-scope analytical assertions.

The classifier requires the same versioned target claim, proposition and
exact instrument/timeframe scope. Because findings do not yet bind their
declared method identity to an approved immutable implementation artifact,
matching method IDs/versions/parameters are insufficient for a decisive
comparison. Every in-scope assertion pair therefore remains unresolved until
that provenance is available. It never invents numeric tolerances or treats
missing evidence as agreement.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from mt5_human.domain.analysis.finding import (
    AnalysisFinding,
    BooleanAssertionValue,
    CategoricalAssertionValue,
    EvidenceIdentity,
    FindingIdentity,
    MethodIdentity,
    NumericAssertionValue,
    NumericRangeAssertionValue,
    TargetClaimIdentity,
)
from mt5_human.domain.market_data.data_freshness import FreshnessAssessment
from mt5_human.domain.market_data.temporal import TemporalIntervalProvenance

ConflictStatus = Literal["conflict", "consistent", "unresolved"]
ConflictReasonCode = Literal[
    "OPPOSING_ASSERTION_STANCES",
    "ASSERTIONS_ALIGNED",
    "ASSERTION_MISSING",
    "METHOD_COMPARISON_UNVALIDATED",
    "ASSERTION_INTERVAL_MISSING",
    "ASSERTION_INTERVAL_MISMATCH",
    "ASSERTION_EVIDENCE_MISSING",
    "ASSERTION_STANCE_NOT_DECISIVE",
    "ASSERTION_VALUE_MISSING",
    "ASSERTION_VALUE_INCOMPATIBLE",
    "FRESHNESS_MISSING",
    "INPUT_STALE",
    "FRESHNESS_UNKNOWN",
]


@dataclass(frozen=True, slots=True)
class ConflictAssessment:
    """One reproducible same-scope assertion comparison with supporting inputs."""

    left_finding: FindingIdentity
    right_finding: FindingIdentity
    target_claim: TargetClaimIdentity
    status: ConflictStatus
    reason_code: ConflictReasonCode
    evidence_references: tuple[EvidenceIdentity, ...]
    input_field_paths: tuple[str, ...]

    def __post_init__(self) -> None:
        if not isinstance(self.left_finding, FindingIdentity):
            raise TypeError("left_finding must be FindingIdentity")
        if not isinstance(self.right_finding, FindingIdentity):
            raise TypeError("right_finding must be FindingIdentity")
        if not isinstance(self.target_claim, TargetClaimIdentity):
            raise TypeError("target_claim must be TargetClaimIdentity")
        if self.left_finding == self.right_finding:
            raise ValueError("a finding cannot be compared with itself")
        if self.status not in ("conflict", "consistent", "unresolved"):
            raise ValueError("unsupported conflict status")
        if self.reason_code not in (
            "OPPOSING_ASSERTION_STANCES",
            "ASSERTIONS_ALIGNED",
            "ASSERTION_MISSING",
            "METHOD_COMPARISON_UNVALIDATED",
            "ASSERTION_INTERVAL_MISSING",
            "ASSERTION_INTERVAL_MISMATCH",
            "ASSERTION_EVIDENCE_MISSING",
            "ASSERTION_STANCE_NOT_DECISIVE",
            "ASSERTION_VALUE_MISSING",
            "ASSERTION_VALUE_INCOMPATIBLE",
            "FRESHNESS_MISSING",
            "INPUT_STALE",
            "FRESHNESS_UNKNOWN",
        ):
            raise ValueError("unsupported conflict reason code")
        if self.status == "conflict" and self.reason_code != "OPPOSING_ASSERTION_STANCES":
            raise ValueError("conflict status requires opposing assertion stances")
        if self.status == "consistent" and self.reason_code != "ASSERTIONS_ALIGNED":
            raise ValueError("consistent status requires aligned assertions")
        if self.status == "unresolved" and self.reason_code in (
            "OPPOSING_ASSERTION_STANCES",
            "ASSERTIONS_ALIGNED",
        ):
            raise ValueError("unresolved status requires an unresolved reason code")
        if (
            self.left_finding.finding_id,
            self.left_finding.finding_revision,
        ) > (
            self.right_finding.finding_id,
            self.right_finding.finding_revision,
        ):
            raise ValueError("finding pair must use canonical identity order")
        if not isinstance(self.evidence_references, tuple):
            raise TypeError("evidence_references must be a tuple")
        if not isinstance(self.input_field_paths, tuple):
            raise TypeError("input_field_paths must be a tuple")
        if any(not isinstance(item, EvidenceIdentity) for item in self.evidence_references):
            raise TypeError("every conflict evidence reference must be EvidenceIdentity")
        if any(not isinstance(path, str) or not path.strip() for path in self.input_field_paths):
            raise ValueError("conflict input paths must be non-empty strings")
        if not self.input_field_paths:
            raise ValueError("conflict assessment must identify its input fields")
        if self.status in ("conflict", "consistent") and not self.evidence_references:
            raise ValueError("decisive assertion assessments require evidence references")
        if len(self.evidence_references) != len(set(self.evidence_references)):
            raise ValueError("conflict evidence references must be unique")
        if len(self.input_field_paths) != len(set(self.input_field_paths)):
            raise ValueError("conflict input paths must be unique")


def _finding_key(value: AnalysisFinding) -> tuple[str, str]:
    return (value.identity.finding_id, value.identity.finding_revision)


def _interval_key(
    value: TemporalIntervalProvenance,
) -> tuple[object, object]:
    return (value.interval.start_utc, value.interval.end_utc)


def _evidence_key(value: EvidenceIdentity) -> tuple[str, str, str, str]:
    return (
        value.evidence_kind,
        value.evidence_id,
        value.evidence_revision,
        value.field_reference or "",
    )


def _typed_value_supported(value: object) -> bool:
    return isinstance(
        value,
        (
            BooleanAssertionValue,
            CategoricalAssertionValue,
            NumericAssertionValue,
            NumericRangeAssertionValue,
        ),
    )


def assess_same_scope_conflict(
    left: AnalysisFinding,
    right: AnalysisFinding,
    *,
    freshness_assessments: tuple[tuple[FindingIdentity, FreshnessAssessment], ...],
) -> ConflictAssessment | None:
    """Fail closed when method implementation provenance is unavailable.

    A None result means the pair is outside this classifier's exact comparison
    domain. An unresolved result means it is a candidate but required evidence
    or policy conditions are not met. Current findings carry declared method
    metadata only; they do not bind the producer to an approved immutable
    implementation artifact. Consequently, even exact equality of method IDs,
    versions, families and parameters cannot authorize a decisive conflict or
    consistency result. Every in-scope pair is unresolved until that binding
    exists. Numeric tolerance and cross-method compatibility are not inferred.
    """
    if not isinstance(left, AnalysisFinding) or not isinstance(right, AnalysisFinding):
        raise TypeError("left and right must be AnalysisFinding values")
    if left.identity == right.identity:
        raise ValueError("a finding cannot be compared with itself")
    if not isinstance(freshness_assessments, tuple):
        raise TypeError("freshness_assessments must be a tuple")

    left, right = tuple(sorted((left, right), key=_finding_key))
    if left.target_claim != right.target_claim or left.scope != right.scope:
        return None

    left_assertion, right_assertion = left.assertion, right.assertion
    if left_assertion is None or right_assertion is None:
        return ConflictAssessment(
            left.identity, right.identity, left.target_claim,
            "unresolved", "ASSERTION_MISSING", (),
            ("left.assertion", "right.assertion"),
        )
    if (
        left_assertion.proposition_id != right_assertion.proposition_id
        or left_assertion.proposition_revision != right_assertion.proposition_revision
    ):
        return None

    # Method identity is currently caller-declared metadata only. There is
    # no producer-to-approved-implementation binding in AnalysisFinding, so
    # both a declared match and mismatch are insufficient for a decisive
    # same-method assertion comparison.
    return ConflictAssessment(
        left.identity, right.identity, left.target_claim,
        "unresolved", "METHOD_COMPARISON_UNVALIDATED", (),
        ("left.method", "right.method"),
    )


    left_interval = left_assertion.reference_interval
    right_interval = right_assertion.reference_interval
    if left_interval is None or right_interval is None:
        return ConflictAssessment(
            left.identity, right.identity, left.target_claim,
            "unresolved", "ASSERTION_INTERVAL_MISSING", (),
            ("left.assertion.reference_interval", "right.assertion.reference_interval"),
        )
    if _interval_key(left_interval) != _interval_key(right_interval):
        return ConflictAssessment(
            left.identity, right.identity, left.target_claim,
            "unresolved", "ASSERTION_INTERVAL_MISMATCH", (),
            ("left.assertion.reference_interval", "right.assertion.reference_interval"),
        )

    if not left_assertion.evidence_references or not right_assertion.evidence_references:
        return ConflictAssessment(
            left.identity, right.identity, left.target_claim,
            "unresolved", "ASSERTION_EVIDENCE_MISSING", (),
            ("left.assertion.evidence_references", "right.assertion.evidence_references"),
        )

    freshness_by_key: dict[tuple[str, str], FreshnessAssessment] = {}
    compared = {_finding_key(left), _finding_key(right)}
    for entry in freshness_assessments:
        if not isinstance(entry, tuple) or len(entry) != 2:
            raise TypeError("each freshness entry must be a two-item tuple")
        identity, assessment = entry
        if not isinstance(identity, FindingIdentity):
            raise TypeError("freshness keys must be FindingIdentity values")
        if not isinstance(assessment, FreshnessAssessment):
            raise TypeError("freshness values must be FreshnessAssessment values")
        key = (identity.finding_id, identity.finding_revision)
        if key not in compared:
            raise ValueError("freshness may only reference the compared findings")
        if key in freshness_by_key:
            raise ValueError("one freshness assessment is allowed per finding")
        freshness_by_key[key] = assessment

    if set(freshness_by_key) != compared:
        return ConflictAssessment(
            left.identity, right.identity, left.target_claim,
            "unresolved", "FRESHNESS_MISSING", (),
            ("left.freshness_assessment", "right.freshness_assessment"),
        )
    if any(item.status in ("stale", "expired") for item in freshness_by_key.values()):
        return ConflictAssessment(
            left.identity, right.identity, left.target_claim,
            "unresolved", "INPUT_STALE", (),
            ("left.freshness_assessment.status", "right.freshness_assessment.status"),
        )
    if any(item.status == "unknown" for item in freshness_by_key.values()):
        return ConflictAssessment(
            left.identity, right.identity, left.target_claim,
            "unresolved", "FRESHNESS_UNKNOWN", (),
            ("left.freshness_assessment.status", "right.freshness_assessment.status"),
        )

    decisive = {"supports", "contradicts"}
    if left_assertion.stance not in decisive or right_assertion.stance not in decisive:
        return ConflictAssessment(
            left.identity, right.identity, left.target_claim,
            "unresolved", "ASSERTION_STANCE_NOT_DECISIVE", (),
            ("left.assertion.stance", "right.assertion.stance"),
        )

    left_value, right_value = left_assertion.value, right_assertion.value
    if left_value is None or right_value is None:
        return ConflictAssessment(
            left.identity, right.identity, left.target_claim,
            "unresolved", "ASSERTION_VALUE_MISSING", (),
            ("left.assertion.value", "right.assertion.value"),
        )
    if (
        not _typed_value_supported(left_value)
        or not _typed_value_supported(right_value)
        or type(left_value) is not type(right_value)
        or left_value != right_value
    ):
        return ConflictAssessment(
            left.identity, right.identity, left.target_claim,
            "unresolved", "ASSERTION_VALUE_INCOMPATIBLE", (),
            ("left.assertion.value", "right.assertion.value"),
        )

    evidence = tuple(
        sorted(
            set(left_assertion.evidence_references + right_assertion.evidence_references),
            key=_evidence_key,
        )
    )
    paths = (
        "left.assertion.proposition_id",
        "left.assertion.proposition_revision",
        "left.assertion.stance",
        "left.assertion.value",
        "left.assertion.reference_interval",
        "left.assertion.evidence_references",
        "right.assertion.stance",
        "right.assertion.value",
        "right.assertion.reference_interval",
        "right.assertion.evidence_references",
        "left.method",
        "right.method",
        "left.freshness_assessment.status",
        "right.freshness_assessment.status",
    )
    if left_assertion.stance != right_assertion.stance:
        return ConflictAssessment(
            left.identity, right.identity, left.target_claim,
            "conflict", "OPPOSING_ASSERTION_STANCES", evidence, paths,
        )
    return ConflictAssessment(
        left.identity, right.identity, left.target_claim,
        "consistent", "ASSERTIONS_ALIGNED", evidence, paths,
    )
