"""Platform-neutral schemas for analysis findings and evidence lineage.

The module carries immutable references and specialist-owned confidence
metadata. It does not calculate findings, classify regimes, resolve conflicts,
decide dependency, aggregate confidence, or orchestrate analysis.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, TypeAlias

from mt5_human.contracts.market_data import (
    InputSeriesReference,
    MarketTemporalProvenance,
    ProvenanceFieldStatus,
    SourceRecordReference,
)


def _require_tuple(name: str, value: object) -> None:
    """Enforce immutable tuple containers at this data boundary."""
    if not isinstance(value, tuple):
        raise TypeError(f"{name} must be a tuple")


ParameterValue: TypeAlias = str | int | float | bool | None
PairwiseDisposition = Literal["independent", "dependent", "unknown"]
FindingCompleteness = Literal["complete", "partial", "unknown"]
ObservationKind = Literal[
    "market_observation",
    "vision_observation",
    "chart_state",
    "other",
]
DependencyReasonCode = Literal[
    "SHARED_PRIMARY_ORIGIN",
    "SHARED_DERIVATION",
    "OVERLAPPING_SOURCE_RECORDS",
    "OVERLAPPING_SERIES_INTERVAL",
    "COMMON_CAUSAL_INPUT",
    "LINEAGE_MISSING_SOURCE",
    "LINEAGE_MISSING_SERIES_IDENTITY",
    "LINEAGE_MISSING_SERIES_VERSION",
    "LINEAGE_MISSING_REFERENCE_INTERVAL",
    "LINEAGE_MISSING_METHOD_VERSION",
    "LINEAGE_MISSING_MEASURE_VERSION",
    "LINEAGE_MISSING_PARAMETERS",
    "LINEAGE_INCOMPLETE_PARENT",
    "LINEAGE_CYCLE_OR_DANGLING_REFERENCE",
    "INPUT_STALE",
    "SAME_SCOPE_CONFLICT_UNRESOLVED",
    "METHOD_UNSUPPORTED",
    "POLICY_UNSUPPORTED",
    "INDEPENDENCE_VALIDATION_INSUFFICIENT",
    "INDEPENDENCE_VALIDATED",
    "LINEAGE_DUPLICATE_IDENTITY",
    "LINEAGE_PROVENANCE_INCONSISTENT",
]


@dataclass(frozen=True, slots=True)
class FindingReference:
    """Stable identity of one immutable finding revision."""

    finding_id: str
    finding_revision: str


@dataclass(frozen=True, slots=True)
class TargetClaimReference:
    """Identity of the exact analysis question/claim being evaluated."""

    claim_id: str
    claim_revision: str


@dataclass(frozen=True, slots=True)
class EvidenceReference:
    """Reference to an immutable evidence artifact and optional exact field."""

    evidence_kind: str
    evidence_id: str
    evidence_revision: str
    field_reference: str | None


@dataclass(frozen=True, slots=True)
class SourceObservationReference:
    """Reference to one observation without copying its producing schema."""

    observation_kind: ObservationKind
    observation_id: str
    observation_revision: str
    field_reference: str | None


@dataclass(frozen=True, slots=True)
class MethodParameter:
    """Inspectable method parameter; a digest alone is not a substitute."""

    name: str
    value: ParameterValue
    unit: str | None


@dataclass(frozen=True, slots=True)
class MethodReference:
    """Versioned method identity and its explicit parameter values."""

    method_id: str
    method_version: str
    method_family: str
    parameters: tuple[MethodParameter, ...]

    def __post_init__(self) -> None:
        _require_tuple("parameters", self.parameters)


@dataclass(frozen=True, slots=True)
class MeasureIdentityReference:
    """Stable identity of an upstream derived-measure revision."""

    measure_id: str
    measure_version: str


@dataclass(frozen=True, slots=True)
class MeasureReference:
    """Versioned derived measure, formula owner, parameters and upstream refs."""

    measure_id: str
    measure_version: str
    owner_id: str
    owner_version: str
    parameters: tuple[MethodParameter, ...]
    unit: str
    upstream_measures: tuple[MeasureIdentityReference, ...]

    def __post_init__(self) -> None:
        _require_tuple("parameters", self.parameters)
        _require_tuple("upstream_measures", self.upstream_measures)


@dataclass(frozen=True, slots=True)
class ConfidenceMetadata:
    """Specialist-defined confidence semantics; never a universal score."""

    value: float | None
    scale_id: str
    semantics_id: str
    semantics_version: str
    calibration_id: str | None
    calibration_version: str | None


@dataclass(frozen=True, slots=True)
class FindingProvenance:
    """Complete trace references and exact temporal scope for one finding."""

    source_observations: tuple[SourceObservationReference, ...]
    evidence_references: tuple[EvidenceReference, ...]
    source_records: tuple[SourceRecordReference, ...]
    input_series: tuple[InputSeriesReference, ...]
    temporal: MarketTemporalProvenance
    completeness: FindingCompleteness
    field_states: tuple[ProvenanceFieldStatus, ...]
    missing_reason_codes: tuple[str, ...]

    def __post_init__(self) -> None:
        _require_tuple("source_observations", self.source_observations)
        _require_tuple("evidence_references", self.evidence_references)
        _require_tuple("source_records", self.source_records)
        _require_tuple("input_series", self.input_series)
        _require_tuple("field_states", self.field_states)
        _require_tuple("missing_reason_codes", self.missing_reason_codes)


@dataclass(frozen=True, slots=True)
class AnalysisScopeReference:
    """Exact instrument and timeframe revision scope for one finding."""

    instrument_id: str
    instrument_revision: str
    timeframe_id: str
    timeframe_revision: str


@dataclass(frozen=True, slots=True)
class AnalysisFinding:
    """Immutable analysis finding envelope, not an analytical algorithm."""

    identity: FindingReference
    target_claim: TargetClaimReference
    scope: AnalysisScopeReference
    finding_family: str
    finding_type: str
    method: MethodReference
    measures: tuple[MeasureReference, ...]
    parent_findings: tuple[FindingReference, ...]
    provenance: FindingProvenance
    confidence: ConfidenceMetadata | None
    assertion: FindingAssertion | None = None

    def __post_init__(self) -> None:
        _require_tuple("measures", self.measures)
        _require_tuple("parent_findings", self.parent_findings)


@dataclass(frozen=True, slots=True)
class DependencyReasonEvidence:
    """Evidence references and input-field paths supporting one dependency reason."""

    reason_code: DependencyReasonCode
    evidence_references: tuple[EvidenceReference, ...]
    input_field_paths: tuple[str, ...]

    def __post_init__(self) -> None:
        _require_tuple("evidence_references", self.evidence_references)
        _require_tuple("input_field_paths", self.input_field_paths)
        if not self.evidence_references and not self.input_field_paths:
            raise ValueError(
                "reason evidence must identify evidence or an input field"
            )
        for path in self.input_field_paths:
            if not isinstance(path, str) or not path.strip():
                raise ValueError(
                    "reason evidence input paths must be non-empty strings"
                )



AssertionStance = Literal["supports", "contradicts", "qualifies", "unknown", "ambiguous"]
NumericRangeBoundary = Literal[
    "closed",
    "open",
    "left_closed_right_open",
    "left_open_right_closed",
]


@dataclass(frozen=True, slots=True)
class CategoricalAssertionValue:
    """Versioned categorical result; category identity is not free-form prose."""

    value_id: str
    value_revision: str


@dataclass(frozen=True, slots=True)
class BooleanAssertionValue:
    """Explicit binary result where the specialist's proposition is boolean."""

    value: bool


@dataclass(frozen=True, slots=True)
class NumericAssertionValue:
    """Numeric result with unit and optional specialist comparator identity."""

    value: float
    unit: str
    comparator_id: str | None
    comparator_version: str | None


@dataclass(frozen=True, slots=True)
class NumericRangeAssertionValue:
    """Numeric range with explicit boundary semantics and specialist comparator."""

    lower: float
    upper: float
    unit: str
    boundary: NumericRangeBoundary
    comparator_id: str | None
    comparator_version: str | None


AssertionValue: TypeAlias = (
    CategoricalAssertionValue
    | BooleanAssertionValue
    | NumericAssertionValue
    | NumericRangeAssertionValue
)


@dataclass(frozen=True, slots=True)
class FindingAssertion:
    """Typed conclusion about one versioned proposition, scoped by its finding."""

    proposition_id: str
    proposition_revision: str
    stance: AssertionStance
    value: AssertionValue | None
    evidence_references: tuple[EvidenceReference, ...]
    reference_interval: TemporalIntervalData | None

    def __post_init__(self) -> None:
        _require_tuple("assertion evidence_references", self.evidence_references)


@dataclass(frozen=True, slots=True)
class PairwiseDependencyOutcome:
    """Recorded pairwise disposition; Domain owns how it is determined."""

    comparison_id: str
    comparison_revision: str
    left_finding: FindingReference
    right_finding: FindingReference
    comparison_scope: AnalysisScopeReference
    target_claim: TargetClaimReference
    policy_id: str
    policy_version: str
    disposition: PairwiseDisposition
    reason_codes: tuple[DependencyReasonCode, ...]
    validation_evidence: tuple[EvidenceReference, ...]
    reason_evidence: tuple[DependencyReasonEvidence, ...] = ()

    def __post_init__(self) -> None:
        _require_tuple("reason_codes", self.reason_codes)
        _require_tuple("validation_evidence", self.validation_evidence)
        _require_tuple("reason_evidence", self.reason_evidence)
        if self.disposition not in ("independent", "dependent", "unknown"):
            raise ValueError("unsupported pairwise dependency disposition")
        if not isinstance(self.comparison_scope, AnalysisScopeReference):
            raise TypeError("comparison scope must use AnalysisScopeReference")
        if self.left_finding == self.right_finding:
            raise ValueError("a finding cannot be compared with itself")
        if not self.reason_codes:
            raise ValueError(
                "pairwise dependency outcomes require at least one reason code"
            )
        if len(self.reason_codes) != len(set(self.reason_codes)):
            raise ValueError("dependency reason codes must be unique")
        evidence_codes = tuple(item.reason_code for item in self.reason_evidence)
        if len(evidence_codes) != len(set(evidence_codes)):
            raise ValueError("reason evidence must contain each reason code once")
        if set(evidence_codes) != set(self.reason_codes):
            raise ValueError("reason evidence must cover every dependency reason code")
        dependent_codes = {
            "SHARED_PRIMARY_ORIGIN",
            "SHARED_DERIVATION",
            "OVERLAPPING_SOURCE_RECORDS",
            "OVERLAPPING_SERIES_INTERVAL",
            "COMMON_CAUSAL_INPUT",
        }
        if self.disposition == "independent":
            if dependent_codes.intersection(self.reason_codes):
                raise ValueError(
                    "dependent lineage evidence cannot be marked independent"
                )
            if self.reason_codes != ("INDEPENDENCE_VALIDATED",):
                raise ValueError(
                    "independent disposition requires only INDEPENDENCE_VALIDATED"
                )
            if not self.validation_evidence:
                raise ValueError("independent disposition requires validation evidence")
        elif "INDEPENDENCE_VALIDATED" in self.reason_codes:
            raise ValueError("INDEPENDENCE_VALIDATED requires independent disposition")
        elif self.disposition == "dependent" and not dependent_codes.intersection(
            self.reason_codes
        ):
            raise ValueError("dependent disposition requires shared-lineage evidence")
        elif self.disposition == "unknown" and dependent_codes.intersection(
            self.reason_codes
        ):
            raise ValueError("known dependent lineage cannot be marked unknown")
