"""Canonical Domain identities for source records and price-series revisions."""

from __future__ import annotations

from dataclasses import dataclass


def _require_text(name: str, value: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


@dataclass(frozen=True, slots=True)
class SourceRecordIdentity:
    """Stable identity of one immutable source record revision."""

    source_id: str
    source_revision: str
    record_id: str
    record_revision: str

    def __post_init__(self) -> None:
        for name, value in (
            ("source_id", self.source_id),
            ("source_revision", self.source_revision),
            ("record_id", self.record_id),
            ("record_revision", self.record_revision),
        ):
            _require_text(name, value)


@dataclass(frozen=True, slots=True)
class PriceSeriesIdentity:
    """Stable identity and instrument/timeframe scope of one series revision."""

    series_id: str
    series_revision: str
    instrument_id: str
    instrument_revision: str
    timeframe_id: str
    timeframe_revision: str
    source_id: str
    source_revision: str
    unit: str

    def __post_init__(self) -> None:
        for name, value in (
            ("series_id", self.series_id),
            ("series_revision", self.series_revision),
            ("instrument_id", self.instrument_id),
            ("instrument_revision", self.instrument_revision),
            ("timeframe_id", self.timeframe_id),
            ("timeframe_revision", self.timeframe_revision),
            ("source_id", self.source_id),
            ("source_revision", self.source_revision),
            ("unit", self.unit),
        ):
            _require_text(name, value)
