"""Canonical, deterministic temporal semantics for market observations.

This module accepts explicit instants only. It never consults a system clock,
timezone setting, market calendar, broker, terminal, filesystem, or network.
Source-local datetimes and their clock/timezone provenance remain available;
UTC normalization is used only for comparison and elapsed-time calculations.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from typing import Literal
from zoneinfo import ZoneInfo

UTC = timezone.utc
Fold = Literal[0, 1]


class TemporalValidationError(ValueError):
    """Base error for invalid or insufficient temporal input."""


class NaiveDateTimeError(TemporalValidationError):
    """Raised when an instant has no explicit timezone offset."""


class AmbiguousLocalTimeError(TemporalValidationError):
    """Raised when a repeated local wall time lacks explicit fold evidence."""


class NonexistentLocalTimeError(TemporalValidationError):
    """Raised when a local wall time does not exist in its timezone."""


class InvalidFoldError(TemporalValidationError):
    """Raised when fold metadata is inconsistent with the supplied instant."""


class UnsupportedTimezoneError(TemporalValidationError):
    """Raised when timezone ambiguity semantics cannot be verified safely."""


class InvalidIntervalError(TemporalValidationError):
    """Raised when an interval is empty or reversed."""


class InconsistentTimezoneProvenanceError(TemporalValidationError):
    """Raised when supplied timezone provenance contradicts the datetime."""


def _valid_zoneinfo_folds(value: datetime, zone: ZoneInfo) -> tuple[Fold, ...]:
    """Return folds that round-trip to the same valid local wall time."""
    wall_time = value.replace(tzinfo=None)
    valid: list[Fold] = []

    for fold in (0, 1):
        candidate = wall_time.replace(tzinfo=zone, fold=fold)
        round_trip = candidate.astimezone(UTC).astimezone(zone)
        if (
            round_trip.replace(tzinfo=None) == wall_time
            and round_trip.fold == fold
        ):
            valid.append(fold)

    return tuple(valid)


def normalize_instant(
    value: datetime,
    *,
    ambiguous_fold: Fold | None = None,
) -> datetime:
    """Return an aware instant normalized to UTC without guessing local time.

    For a ZoneInfo wall time repeated during a daylight-saving transition,
    callers must supply ambiguous_fold and the datetime's fold must match it.
    Nonexistent wall times and naive datetimes are rejected. Only standard-
    library ZoneInfo and fixed-offset timezone objects are accepted; custom
    tzinfo implementations are rejected because their DST ambiguity semantics
    cannot be inferred safely.
    """
    if not isinstance(value, datetime):
        raise TypeError("value must be a datetime")

    if value.tzinfo is None or value.utcoffset() is None:
        raise NaiveDateTimeError("an explicit timezone-aware instant is required")

    if isinstance(value.tzinfo, ZoneInfo):
        valid_folds = _valid_zoneinfo_folds(value, value.tzinfo)
        if not valid_folds:
            raise NonexistentLocalTimeError(
                "the supplied local wall time does not exist in its timezone"
            )

        if len(valid_folds) == 2:
            if ambiguous_fold is None:
                raise AmbiguousLocalTimeError(
                    "an explicit fold is required for an ambiguous local time"
                )
            if ambiguous_fold not in valid_folds or value.fold != ambiguous_fold:
                raise InvalidFoldError(
                    "ambiguous_fold must match the datetime's valid fold"
                )
        elif ambiguous_fold is not None:
            raise InvalidFoldError(
                "ambiguous_fold was supplied for an unambiguous local time"
            )
    elif isinstance(value.tzinfo, timezone):
        if ambiguous_fold is not None:
            raise InvalidFoldError(
                "ambiguous_fold is not valid for a fixed-offset timezone"
            )
    else:
        raise UnsupportedTimezoneError(
            "timezone must be a standard-library ZoneInfo or fixed offset"
        )

    return value.astimezone(UTC)


@dataclass(frozen=True, slots=True)
class SourceTimestamp:
    """One timestamp with its original source clock and timezone provenance."""

    value: datetime
    source_clock_id: str | None = None
    source_timezone_id: str | None = None
    source_timezone_database_version: str | None = None
    source_utc_offset_seconds: int | None = None
    ambiguous_fold: Fold | None = None
    _normalized_utc: datetime = field(init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        normalized = normalize_instant(
            self.value, ambiguous_fold=self.ambiguous_fold
        )
        actual_offset = self.value.utcoffset()
        if (
            self.source_utc_offset_seconds is not None
            and actual_offset is not None
            and actual_offset.total_seconds() != self.source_utc_offset_seconds
        ):
            raise InconsistentTimezoneProvenanceError(
                "source UTC offset does not match the datetime offset"
            )
        if (
            self.source_timezone_id is not None
            and isinstance(self.value.tzinfo, ZoneInfo)
            and self.value.tzinfo.key != self.source_timezone_id
        ):
            raise InconsistentTimezoneProvenanceError(
                "source timezone identity does not match the ZoneInfo key"
            )
        for name, item in (
            ("source_clock_id", self.source_clock_id),
            ("source_timezone_id", self.source_timezone_id),
            ("source_timezone_database_version", self.source_timezone_database_version),
        ):
            if item is not None and not item.strip():
                raise InconsistentTimezoneProvenanceError(
                    f"{name} cannot be blank when supplied"
                )
        object.__setattr__(self, "_normalized_utc", normalized)

    @property
    def normalized_utc(self) -> datetime:
        """Return the normalized instant while retaining source provenance."""
        return self._normalized_utc


@dataclass(frozen=True, slots=True)
class TemporalInterval:
    """A timezone-aware, start-inclusive and end-exclusive interval."""

    start: datetime
    end: datetime
    start_ambiguous_fold: Fold | None = None
    end_ambiguous_fold: Fold | None = None
    _start_utc: datetime = field(init=False, repr=False, compare=False)
    _end_utc: datetime = field(init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        start_utc = normalize_instant(
            self.start, ambiguous_fold=self.start_ambiguous_fold
        )
        end_utc = normalize_instant(self.end, ambiguous_fold=self.end_ambiguous_fold)
        if start_utc >= end_utc:
            raise InvalidIntervalError("interval must satisfy start < end")
        object.__setattr__(self, "_start_utc", start_utc)
        object.__setattr__(self, "_end_utc", end_utc)

    @property
    def start_utc(self) -> datetime:
        """Return the normalized inclusive start instant."""
        return self._start_utc

    @property
    def end_utc(self) -> datetime:
        """Return the normalized exclusive end instant."""
        return self._end_utc


@dataclass(frozen=True, slots=True)
class TemporalIntervalProvenance:
    """A validated half-open interval retaining provenance for both endpoints."""

    start: SourceTimestamp
    end: SourceTimestamp
    _interval: TemporalInterval = field(init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        interval = TemporalInterval(
            self.start.value,
            self.end.value,
            start_ambiguous_fold=self.start.ambiguous_fold,
            end_ambiguous_fold=self.end.ambiguous_fold,
        )
        object.__setattr__(self, "_interval", interval)

    @property
    def interval(self) -> TemporalInterval:
        """Return the validated semantic interval."""
        return self._interval


def intervals_overlap(left: TemporalInterval, right: TemporalInterval) -> bool:
    """Return strict half-open interval overlap, independent of series identity.

    Callers that use overlap as evidence of shared input must separately prove
    that both intervals refer to the same canonical series and immutable
    series revision. Time overlap alone never establishes common origin.
    """
    return max(left.start_utc, right.start_utc) < min(
        left.end_utc, right.end_utc
    )


def age_at(
    reference_instant: datetime,
    observed_instant: datetime,
    *,
    reference_ambiguous_fold: Fold | None = None,
    observed_ambiguous_fold: Fold | None = None,
) -> timedelta:
    """Return signed elapsed time at an explicitly supplied reference instant."""
    reference_utc = normalize_instant(
        reference_instant, ambiguous_fold=reference_ambiguous_fold
    )
    observed_utc = normalize_instant(
        observed_instant, ambiguous_fold=observed_ambiguous_fold
    )
    return reference_utc - observed_utc


@dataclass(frozen=True, slots=True)
class TemporalProvenance:
    """Keep event, observation and ingestion timestamps and clocks distinct."""

    event_time: SourceTimestamp | None = None
    observation_time: SourceTimestamp | None = None
    ingestion_time: SourceTimestamp | None = None
    reference_interval: TemporalIntervalProvenance | None = None
