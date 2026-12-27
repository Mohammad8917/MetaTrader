"""Canonical immutable Domain model for analytical findings and provenance.

This is an internal Domain value model, not a boundary Contract. It imports
only other Domain value semantics. Contract DTO mapping is performed outside
Domain and must preserve every identity, revision, temporal and uncertainty
field without changing analytical meaning.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Literal, TypeAlias

from mt5_human.domain.market_data.price_series import (
    PriceSeriesIdentity,
    SourceRecordIdentity,
)
from mt5_human.domain.market_data.temporal import TemporalProvenance


ParameterValue: TypeAlias = str | int | float | bool | None
FindingCompleteness = Literal["complete", "partial", "unknown"]
ObservationKind = Literal[
    "market_observation",
    "vision_observation",
    "chart_state",
    "other",
]
ProvenanceFieldState = Literal[
    "present",
    "absent",
    "unknown",
    "not_applicable",
    "redacted",
]


def _require_text(name: str, value: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


def _require_tuple(name: str, value: object) -> None:
    if not isinstance(value, tuple):
        raise TypeError(f"{name} must be a tuple")


def _require_items(name: str, value: object, item_type: type[object]) -> None:
    _require_tuple(name, value)
    for index, item in enumerate(value):
        if not isinstance(item, item_type):
            raise TypeError(
                f"{name}[{index}] must be {item_type.__name__}"
            )


def _require_unique(name: str, values: tuple[object, ...]) -> None:
    if len(values) != len(set(values)):
        raise ValueError(f"{name} must not contain duplicate entries")


def _require_choice(name: str, value: str, allowed: tuple[str, ...]) -> None:
    if value not in allowed:
        raise ValueError(f"{name} has unsupported value: {value!r}")


@dataclass(frozen=True, slots=True)
class FindingIdentity:
    """Stable identity of one immutable finding revision."""

    finding_id: str
    finding_revision: str

    def __post_init__(self) -> None:
        _require_text("finding_id", self.finding_id)
        _require_text("finding_revision", self.finding_revision)


@dataclass(frozen=True, slots=True)
class TargetClaimIdentity:
    """Identity of the exact analytical question evaluated by a finding."""

    claim_id: str
    claim_revision: str

    def __post_init__(self) -> None:
        _require_text("claim_id", self.claim_id)
        _require_text("claim_revision", self.claim_revision)


@dataclass(frozen=True, slots=True)
class SourceObservationIdentity:
    """Reference to one source observation and optional exact field."""

    observation_kind: ObservationKind
    observation_id: str
    observation_revision: str
    field_reference: str | None

    def __post_init__(self) -> None:
        _require_choice(
            "observation kind",
            self.observation_kind,
            ("market_observation", "vision_observation", "chart_state", "other"),
        )
        _require_text("observation_id", self.observation_id)
        _require_text("observation_revision", self.observation_revision)
        if self.field_reference is not None:
            _require_text("field_reference", self.field_reference)


@dataclass(frozen=True, slots=True)
class EvidenceIdentity:
    """Reference to one immutable evidence artifact and optional exact field."""

    evidence_kind: str
    evidence_id: str
    evidence_revision: str
    field_reference: str | None

    def __post_init__(self) -> None:
        _require_text("evidence_kind", self.evidence_kind)
        _require_text("evidence_id", self.evidence_id)
        _require_text("evidence_revision", self.evidence_revision)
        if self.field_reference is not None:
            _require_text("field_reference", self.field_reference)


@dataclass(frozen=True, slots=True)
class MethodParameter:
    """Inspectable method parameter with an explicit optional unit."""

    name: str
    value: ParameterValue
    unit: str | None

    def __post_init__(self) -> None:
        _require_text("parameter name", self.name)
        if self.unit is not None:
            _require_text("parameter unit", self.unit)
        if self.value is not None:
            if type(self.value) not in (str, int, float, bool):
                raise TypeError("parameter value must be a supported scalar")
            if isinstance(self.value, float) and not isfinite(self.value):
                raise ValueError("floating-point parameter values must be finite")


@dataclass(frozen=True, slots=True)
class MethodIdentity:
    """Versioned method identity, family and complete inspectable parameters."""

    method_id: str
    method_version: str
    method_family: str
    parameters: tuple[MethodParameter, ...]

    def __post_init__(self) -> None:
        for name, value in (
            ("method_id", self.method_id),
            ("method_version", self.method_version),
            ("method_family", self.method_family),
        ):
            _require_text(name, value)
        _require_items("parameters", self.parameters, MethodParameter)
        names = tuple(parameter.name for parameter in self.parameters)
        if len(names) != len(set(names)):
            raise ValueError("method parameter names must be unique")


@dataclass(frozen=True, slots=True)
class MeasureIdentity:
    """Stable identity of one upstream derived-measure revision."""

    measure_id: str
    measure_version: str

    def __post_init__(self) -> None:
        _require_text("measure_id", self.measure_id)
        _require_text("measure_version", self.measure_version)


@dataclass(frozen=True, slots=True)
class MeasureReference:
    """Versioned measure, unique formula owner, parameters, unit and lineage."""

    measure_id: str
    measure_version: str
    owner_id: str
    owner_version: str
    parameters: tuple[MethodParameter, ...]
    unit: str
    upstream_measures: tuple[MeasureIdentity, ...]

    def __post_init__(self) -> None:
        for name, value in (
            ("measure_id", self.measure_id),
            ("measure_version", self.measure_version),
            ("owner_id", self.owner_id),
            ("owner_version", self.owner_version),
            ("unit", self.unit),
        ):
            _require_text(name, value)
        _require_items("parameters", self.parameters, MethodParameter)
        _require_items("upstream_measures", self.upstream_measures, MeasureIdentity)
        names = tuple(parameter.name for parameter in self.parameters)
        if len(names) != len(set(names)):
            raise ValueError("measure parameter names must be unique")
        upstream = tuple(
            (item.measure_id, item.measure_version) for item in self.upstream_measures
        )
        if len(upstream) != len(set(upstream)):
            raise ValueError("upstream measure references must be unique")


@dataclass(frozen=True, slots=True)
class ConfidenceMetadata:
    """Specialist-owned confidence scale, semantics and calibration reference."""

    value: float | None
    scale_id: str
    semantics_id: str
    semantics_version: str
    calibration_id: str | None
    calibration_version: str | None

    def __post_init__(self) -> None:
        for name, value in (
            ("scale_id", self.scale_id),
            ("semantics_id", self.semantics_id),
            ("semantics_version", self.semantics_version),
        ):
            _require_text(name, value)
        if self.value is not None:
            if isinstance(self.value, bool) or not isinstance(self.value, (int, float)):
                raise TypeError("confidence value must be a numeric scalar")
            if not isfinite(self.value):
                raise ValueError("confidence value must be finite when supplied")
        if (self.calibration_id is None) != (self.calibration_version is None):
            raise ValueError("calibration identity and version must be supplied together")
        if self.calibration_id is not None:
            _require_text("calibration_id", self.calibration_id)
            _require_text("calibration_version", self.calibration_version)


@dataclass(frozen=True, slots=True)
class ProvenanceFieldStatus:
    """Distinguish present, absent, unknown, inapplicable and redacted fields."""

    field_path: str
    state: ProvenanceFieldState
    reason_code: str | None

    def __post_init__(self) -> None:
        _require_text("field_path", self.field_path)
        _require_choice(
            "provenance field state",
            self.state,
            ("present", "absent", "unknown", "not_applicable", "redacted"),
        )
        if self.reason_code is not None:
            _require_text("reason_code", self.reason_code)


@dataclass(frozen=True, slots=True)
class FindingProvenance:
    """Source/evidence lineage, series identity, temporal facts and completeness."""

    source_observations: tuple[SourceObservationIdentity, ...]
    evidence_references: tuple[EvidenceIdentity, ...]
    source_records: tuple[SourceRecordIdentity, ...]
    input_series: tuple[PriceSeriesIdentity, ...]
    temporal: TemporalProvenance
    completeness: FindingCompleteness
    field_states: tuple[ProvenanceFieldStatus, ...]
    missing_reason_codes: tuple[str, ...]

    def __post_init__(self) -> None:
        _require_items(
            "source_observations", self.source_observations, SourceObservationIdentity
        )
        _require_items("evidence_references", self.evidence_references, EvidenceIdentity)
        _require_items("source_records", self.source_records, SourceRecordIdentity)
        _require_items("input_series", self.input_series, PriceSeriesIdentity)
        _require_items("field_states", self.field_states, ProvenanceFieldStatus)
        _require_items("missing_reason_codes", self.missing_reason_codes, str)
        if not isinstance(self.temporal, TemporalProvenance):
            raise TypeError("temporal must be a TemporalProvenance")
        _require_unique("source_observations", self.source_observations)
        _require_unique("evidence_references", self.evidence_references)
        _require_unique("source_records", self.source_records)
        _require_unique("input_series", self.input_series)
        _require_choice(
            "provenance completeness",
            self.completeness,
            ("complete", "partial", "unknown"),
        )
        field_paths = tuple(item.field_path for item in self.field_states)
        if len(field_paths) != len(set(field_paths)):
            raise ValueError("provenance field paths must be unique")
        if len(self.missing_reason_codes) != len(set(self.missing_reason_codes)):
            raise ValueError("missing reason codes must be unique")
        for reason in self.missing_reason_codes:
            _require_text("missing reason code", reason)


@dataclass(frozen=True, slots=True)
class AnalysisScopeIdentity:
    """Exact canonical instrument and timeframe revision scope."""

    instrument_id: str
    instrument_revision: str
    timeframe_id: str
    timeframe_revision: str

    def __post_init__(self) -> None:
        for name, value in (
            ("instrument_id", self.instrument_id),
            ("instrument_revision", self.instrument_revision),
            ("timeframe_id", self.timeframe_id),
            ("timeframe_revision", self.timeframe_revision),
        ):
            _require_text(name, value)


@dataclass(frozen=True, slots=True)
class AnalysisFinding:
    """Canonical internal finding consumed by Domain analysis policies."""

    identity: FindingIdentity
    target_claim: TargetClaimIdentity
    scope: AnalysisScopeIdentity
    finding_family: str
    finding_type: str
    method: MethodIdentity
    measures: tuple[MeasureReference, ...]
    parent_findings: tuple[FindingIdentity, ...]
    provenance: FindingProvenance
    confidence: ConfidenceMetadata | None

    def __post_init__(self) -> None:
        for name, value, expected_type in (
            ("identity", self.identity, FindingIdentity),
            ("target_claim", self.target_claim, TargetClaimIdentity),
            ("scope", self.scope, AnalysisScopeIdentity),
            ("method", self.method, MethodIdentity),
            ("provenance", self.provenance, FindingProvenance),
        ):
            if not isinstance(value, expected_type):
                raise TypeError(f"{name} must be a {expected_type.__name__}")
        if self.confidence is not None and not isinstance(
            self.confidence, ConfidenceMetadata
        ):
            raise TypeError("confidence must be ConfidenceMetadata or None")
        _require_text("finding_family", self.finding_family)
        _require_text("finding_type", self.finding_type)
        _require_items("measures", self.measures, MeasureReference)
        _require_items("parent_findings", self.parent_findings, FindingIdentity)
        _require_unique("parent_findings", self.parent_findings)
        measure_keys = tuple(
            (measure.measure_id, measure.measure_version) for measure in self.measures
        )
        if len(measure_keys) != len(set(measure_keys)):
            raise ValueError("measure identities must be unique within a finding")
        for series in self.provenance.input_series:
            if (
                series.instrument_id != self.scope.instrument_id
                or series.instrument_revision != self.scope.instrument_revision
                or series.timeframe_id != self.scope.timeframe_id
                or series.timeframe_revision != self.scope.timeframe_revision
            ):
                raise ValueError(
                    "every input series must match the finding's instrument/timeframe scope"
                )
