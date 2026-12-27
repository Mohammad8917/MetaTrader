"""Typed coordinate values with explicit chart, pixel, price and time spaces.

This module owns validated, immutable coordinate values only. It does not
perform calibration, coordinate conversion, image processing or interaction.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Literal, TypeAlias


CoordinateSpace: TypeAlias = Literal[
    "captured_image",
    "captured_screen",
    "viewport_local",
    "chart_slot",
    "bar_index",
    "time",
    "price",
]
CoordinateAxis: TypeAlias = Literal["horizontal", "vertical"]
PixelOrigin: TypeAlias = Literal["top_left", "bottom_left"]
CoordinateValue: TypeAlias = int | float | Decimal | datetime

_PIXEL_SPACES = frozenset(
    {"captured_image", "captured_screen", "viewport_local"}
)
_SUPPORTED_SPACES = _PIXEL_SPACES | frozenset(
    {"chart_slot", "bar_index", "time", "price"}
)


@dataclass(frozen=True, slots=True)
class Coordinate:
    """One scalar coordinate whose space, axis and unit are explicit.

    Numeric policy is deliberately space-specific:
    - Pixel and chart-slot coordinates accept finite int/float values.
    - Bar indices are non-negative canonical chronological ordinals scoped to a series and frame; lower values identify older bars.
    - Time coordinates are timezone-aware datetimes.
    - Price coordinates are finite Decimals tied to a price unit and scale.

    No conversion or implicit coercion is performed.
    """

    value: CoordinateValue
    space: CoordinateSpace
    axis: CoordinateAxis
    unit: str
    origin: PixelOrigin | None = None
    scale_id: str | None = None
    series_id: str | None = None
    frame_id: str | None = None

    def __post_init__(self) -> None:
        if self.space not in _SUPPORTED_SPACES:
            raise ValueError(f"unsupported coordinate space: {self.space!r}")
        if self.axis not in ("horizontal", "vertical"):
            raise ValueError(f"unsupported coordinate axis: {self.axis!r}")
        if not isinstance(self.unit, str) or not self.unit.strip():
            raise ValueError("unit must be a non-empty string")

        if self.space in _PIXEL_SPACES:
            self._validate_pixel()
        elif self.space == "chart_slot":
            self._validate_chart_slot()
        elif self.space == "bar_index":
            self._validate_bar_index()
        elif self.space == "time":
            self._validate_time()
        elif self.space == "price":
            self._validate_price()

    def _reject_unused_metadata(self, *, allow: frozenset[str]) -> None:
        optional = {
            "origin": self.origin,
            "scale_id": self.scale_id,
            "series_id": self.series_id,
            "frame_id": self.frame_id,
        }
        for name, value in optional.items():
            if name not in allow and value is not None:
                raise ValueError(f"{name} is not valid for {self.space} coordinates")

    def _validate_pixel(self) -> None:
        if type(self.value) not in (int, float):
            raise TypeError("pixel coordinates require an int or float value")
        if not math.isfinite(float(self.value)):
            raise ValueError("pixel coordinate must be finite")
        if self.unit != "px":
            raise ValueError("pixel coordinates require unit 'px'")
        if self.origin not in ("top_left", "bottom_left"):
            raise ValueError("pixel coordinates require an explicit pixel origin")
        self._reject_unused_metadata(allow=frozenset({"origin"}))

    def _validate_chart_slot(self) -> None:
        if self.axis != "horizontal":
            raise ValueError("chart_slot coordinates must be horizontal")
        if type(self.value) not in (int, float):
            raise TypeError("chart_slot coordinates require an int or float value")
        if not math.isfinite(float(self.value)):
            raise ValueError("chart_slot coordinate must be finite")
        if self.unit != "bar-slot":
            raise ValueError("chart_slot coordinates require unit 'bar-slot'")
        if self.origin is not None:
            raise ValueError("chart_slot coordinates do not have a pixel origin")
        self._reject_unused_metadata(allow=frozenset())

    def _validate_bar_index(self) -> None:
        if self.axis != "horizontal":
            raise ValueError("bar_index coordinates must be horizontal")
        if type(self.value) is not int:
            raise TypeError("bar_index coordinates require an integer value")
        if self.value < 0:
            raise ValueError("bar_index must be non-negative")
        if self.unit != "bar-index":
            raise ValueError("bar_index coordinates require unit 'bar-index'")
        if not isinstance(self.series_id, str) or not self.series_id.strip():
            raise ValueError("bar_index coordinates require a non-empty series_id")
        if not isinstance(self.frame_id, str) or not self.frame_id.strip():
            raise ValueError("bar_index coordinates require a non-empty frame_id")
        self._reject_unused_metadata(allow=frozenset({"series_id", "frame_id"}))

    def _validate_time(self) -> None:
        if self.axis != "horizontal":
            raise ValueError("time coordinates must be horizontal")
        if not isinstance(self.value, datetime):
            raise TypeError("time coordinates require a datetime value")
        if self.value.tzinfo is None or self.value.utcoffset() is None:
            raise ValueError("time coordinates require a timezone-aware datetime")
        if self.unit != "datetime":
            raise ValueError("time coordinates require unit 'datetime'")
        self._reject_unused_metadata(allow=frozenset())

    def _validate_price(self) -> None:
        if self.axis != "vertical":
            raise ValueError("price coordinates must be vertical")
        if not isinstance(self.value, Decimal):
            raise TypeError("price coordinates require a Decimal value")
        if not self.value.is_finite():
            raise ValueError("price coordinate must be finite")
        if not self.unit.strip():
            raise ValueError("price coordinates require an explicit price unit")
        if not isinstance(self.scale_id, str) or not self.scale_id.strip():
            raise ValueError("price coordinates require a non-empty scale_id")
        self._reject_unused_metadata(allow=frozenset({"scale_id"}))
