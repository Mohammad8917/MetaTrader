"""Platform-neutral market-observation and source-provenance schemas.

This module defines boundary data only. It does not acquire market data,
validate domain invariants, interpret time, select a source, or authorize a
non-visual MetaTrader data path.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Literal


def _require_tuple(name: str, value: object) -> None:
    """Enforce immutable tuple containers at this data boundary."""
    if not isinstance(value, tuple):
        raise TypeError(f"{name} must be a tuple")


MarketDataStatus = Literal[
    "complete",
    "partial",
    "stale",
    "unavailable",
    "unsupported",
    "failed",
]
ProvenanceCompleteness = Literal["complete", "partial", "unknown"]
IntervalBoundary = Literal["start_inclusive_end_exclusive"]
Fold = Literal[0, 1]


@dataclass(frozen=True, slots=True)
class SourceRecordReference:
    """Immutable identity of one source record and its source revision."""

    source_id: str
    source_revision: str
    record_id: str
    record_revision: str


@dataclass(frozen=True, slots=True)
class InputSeriesReference:
    """Identity and scope of one immutable input-series revision."""

    series_id: str
    series_revision: str
    instrument_id: str
    instrument_revision: str
    timeframe_id: str
    timeframe_revision: str
    source_id: str
    source_revision: str
    unit: str


@dataclass(frozen=True, slots=True)
class TimestampProvenance:
    """A timestamp plus the source clock and timezone facts actually known."""

    value: datetime
    source_clock_id: str | None
    source_timezone_id: str | None
    source_timezone_database_version: str | None
    source_utc_offset_seconds: int | None
    ambiguous_fold: Fold | None = None


@dataclass(frozen=True, slots=True)
class TemporalIntervalData:
    """Neutral interval endpoints; Domain owns interpretation and validation."""

    start: TimestampProvenance
    end: TimestampProvenance
    boundary: IntervalBoundary = "start_inclusive_end_exclusive"


@dataclass(frozen=True, slots=True)
class MarketTemporalProvenance:
    """Keep event, observation and ingestion clocks semantically distinct."""

    event_time: TimestampProvenance | None
    observation_time: TimestampProvenance | None
    ingestion_time: TimestampProvenance | None
    reference_interval: TemporalIntervalData | None


ProvenanceFieldState = Literal[
    "present",
    "absent",
    "unknown",
    "not_applicable",
    "redacted",
]


@dataclass(frozen=True, slots=True)
class ProvenanceFieldStatus:
    """Distinguish why an individual provenance field is or is not available."""

    field_path: str
    state: ProvenanceFieldState
    reason_code: str | None


@dataclass(frozen=True, slots=True)
class MarketObservationProvenance:
    """Stable provenance envelope for one normalized market observation."""

    observation_id: str
    observation_revision: str
    instrument_id: str
    instrument_revision: str
    timeframe_id: str
    timeframe_revision: str
    input_series: InputSeriesReference
    source_records: tuple[SourceRecordReference, ...]
    temporal: MarketTemporalProvenance
    completeness: ProvenanceCompleteness
    field_states: tuple[ProvenanceFieldStatus, ...]
    missing_reason_codes: tuple[str, ...]

    def __post_init__(self) -> None:
        _require_tuple("source_records", self.source_records)
        _require_tuple("field_states", self.field_states)
        _require_tuple("missing_reason_codes", self.missing_reason_codes)


@dataclass(frozen=True, slots=True)
class MarketDataResult:
    """Explicit boundary result without embedding acquisition behavior."""

    status: MarketDataStatus
    observation: MarketObservationProvenance | None
    reason_codes: tuple[str, ...]

    def __post_init__(self) -> None:
        _require_tuple("reason_codes", self.reason_codes)
