"""Validated price- and time-axis scale descriptions.

This module describes axis semantics and bounds. It deliberately does not
fit calibrations, transform coordinates, read pixels, or quantize prices.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
from typing import Literal, TypeAlias


PriceScaleMode: TypeAlias = Literal["linear", "logarithmic"]
TimeScaleMode: TypeAlias = Literal["elapsed_time", "bar_slots"]
BarTimestampRole: TypeAlias = Literal["bar_open_time", "bar_close_time"]


def _require_aware(value: datetime, field_name: str) -> None:
    if not isinstance(value, datetime):
        raise TypeError(f"{field_name} must be a datetime")
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError(f"{field_name} must be timezone-aware")


def _utc_instant(value: datetime) -> datetime:
    """Return the represented instant in UTC without changing source data."""
    return value.astimezone(timezone.utc)


def _require_identifier(value: str, field_name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} must be a non-empty string")


@dataclass(frozen=True, slots=True)
class PriceAxisScale:
    """Visible price-axis domain and its declared mathematical scale."""

    scale_id: str
    lower_bound: Decimal
    upper_bound: Decimal
    price_unit: str
    mode: PriceScaleMode = "linear"

    def __post_init__(self) -> None:
        _require_identifier(self.scale_id, "scale_id")
        _require_identifier(self.price_unit, "price_unit")
        for name, value in (
            ("lower_bound", self.lower_bound),
            ("upper_bound", self.upper_bound),
        ):
            if not isinstance(value, Decimal):
                raise TypeError(f"{name} must be a Decimal")
            if not value.is_finite():
                raise ValueError(f"{name} must be finite")
        if self.lower_bound >= self.upper_bound:
            raise ValueError("price bounds must be strictly increasing")
        if self.mode not in ("linear", "logarithmic"):
            raise ValueError(f"unsupported price scale mode: {self.mode!r}")
        if self.mode == "logarithmic" and self.lower_bound <= 0:
            raise ValueError("logarithmic price bounds must both be positive")


@dataclass(frozen=True, slots=True)
class BarSlotAnchor:
    """Observed correspondence using a canonical chronological bar ordinal.

    ``bar_index`` is normalized within the identified series/frame so that
    larger values always mean later bars. Source-native indices with reverse
    or otherwise different ordering must be normalized before construction;
    their raw values belong in separate provenance evidence. ``timestamp_role``
    states whether the timestamp represents the bar open or bar close.
    """

    bar_index: int
    timestamp: datetime
    slot_position: Decimal
    timestamp_role: BarTimestampRole

    def __post_init__(self) -> None:
        if type(self.bar_index) is not int:
            raise TypeError("bar_index must be an integer")
        if self.bar_index < 0:
            raise ValueError("bar_index must be non-negative")
        _require_aware(self.timestamp, "timestamp")
        if not isinstance(self.slot_position, Decimal):
            raise TypeError("slot_position must be a Decimal")
        if not self.slot_position.is_finite():
            raise ValueError("slot_position must be finite")
        if not isinstance(self.timestamp_role, str):
            raise TypeError("timestamp_role must be a string")
        if self.timestamp_role not in ("bar_open_time", "bar_close_time"):
            raise ValueError(
                f"unsupported bar timestamp role: {self.timestamp_role!r}"
            )


@dataclass(frozen=True, slots=True)
class TimeAxisScale:
    """Visible time-axis domain with explicit elapsed-time or bar-slot semantics.

    ``elapsed_time`` represents equal elapsed-time distances. ``bar_slots``
    retains observed chronological-bar/time/slot correspondences, so market
    closures and irregular gaps are not silently treated as uniform elapsed
    time. Datetimes are compared by their represented UTC instants; their
    original timezone representations are preserved. This value object does
    not interpolate or extrapolate between anchors.
    """

    scale_id: str
    visible_start: datetime
    visible_end: datetime
    mode: TimeScaleMode
    series_id: str | None = None
    frame_id: str | None = None
    bar_slot_anchors: tuple[BarSlotAnchor, ...] = ()

    def __post_init__(self) -> None:
        _require_identifier(self.scale_id, "scale_id")
        _require_aware(self.visible_start, "visible_start")
        _require_aware(self.visible_end, "visible_end")
        if _utc_instant(self.visible_start) >= _utc_instant(self.visible_end):
            raise ValueError("visible time bounds must be strictly increasing")
        if self.mode not in ("elapsed_time", "bar_slots"):
            raise ValueError(f"unsupported time scale mode: {self.mode!r}")
        if not isinstance(self.bar_slot_anchors, tuple):
            raise TypeError("bar_slot_anchors must be a tuple")
        if any(
            not isinstance(anchor, BarSlotAnchor)
            for anchor in self.bar_slot_anchors
        ):
            raise TypeError("bar_slot_anchors must contain BarSlotAnchor values")

        if self.mode == "elapsed_time":
            if self.series_id is not None or self.frame_id is not None:
                raise ValueError(
                    "elapsed_time mode cannot carry bar series/frame identity"
                )
            if self.bar_slot_anchors:
                raise ValueError("elapsed_time mode cannot carry bar-slot anchors")
            return

        _require_identifier(self.series_id, "series_id")
        _require_identifier(self.frame_id, "frame_id")
        if len(self.bar_slot_anchors) < 2:
            raise ValueError("bar_slots mode requires at least two anchors")

        previous: BarSlotAnchor | None = None
        timestamp_role: BarTimestampRole | None = None
        for anchor in self.bar_slot_anchors:
            if timestamp_role is None:
                timestamp_role = anchor.timestamp_role
            elif anchor.timestamp_role != timestamp_role:
                raise ValueError(
                    "bar-slot anchors must use one consistent timestamp role"
                )
            anchor_instant = _utc_instant(anchor.timestamp)
            if not (
                _utc_instant(self.visible_start)
                <= anchor_instant
                <= _utc_instant(self.visible_end)
            ):
                raise ValueError("bar-slot anchor timestamp is outside visible bounds")
            if previous is not None:
                if anchor.bar_index <= previous.bar_index:
                    raise ValueError("bar indices must be strictly increasing")
                if _utc_instant(anchor.timestamp) <= _utc_instant(previous.timestamp):
                    raise ValueError("bar timestamps must be strictly increasing")
                if anchor.slot_position <= previous.slot_position:
                    raise ValueError("bar slot positions must be strictly increasing")
            previous = anchor
