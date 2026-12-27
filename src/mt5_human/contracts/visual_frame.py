"""Immutable, platform-neutral visual-frame metadata and pixel payload contract.

The capture adapter creates the immutable bytes snapshot. This module validates
its declared layout and provenance; it performs no capture, image processing,
coordinate conversion, I/O, or platform-specific operation.

Pixel coordinates in ImageToScreenMapping refer to pixel centers. The mapping
is descriptive metadata, not an executable transform. Its source origin is the
frame's image_origin and its destination origin is declared explicitly.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import datetime
from typing import Literal, TypeAlias

PixelFormat: TypeAlias = Literal["GRAY8", "RGB8", "BGR8"]
ColorSpace: TypeAlias = Literal["GRAY", "sRGB", "Display-P3"]
ImageOrigin: TypeAlias = Literal["top_left", "bottom_left"]
ScreenOrigin: TypeAlias = Literal["top_left", "bottom_left"]
RotationDegrees: TypeAlias = Literal[0, 90, 180, 270]

_PIXEL_CHANNELS = {"GRAY8": 1, "RGB8": 3, "BGR8": 3}
_COLOR_SPACES = frozenset({"GRAY", "sRGB", "Display-P3"})
_PIXEL_FORMATS = frozenset(_PIXEL_CHANNELS)
_ORIGINS = frozenset({"top_left", "bottom_left"})
_ROTATIONS = frozenset({0, 90, 180, 270})


def _non_empty_text(value: object, field_name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} must be a non-empty string")


def _finite_number(value: object, field_name: str) -> None:
    if type(value) not in (int, float):
        raise TypeError(f"{field_name} must be an int or float, not bool or another type")
    try:
        finite = math.isfinite(float(value))
    except OverflowError:
        finite = False
    if not finite:
        raise ValueError(f"{field_name} must be finite")


@dataclass(frozen=True, slots=True)
class FrameCrop:
    """A positive crop rectangle expressed in source-frame pixel coordinates."""

    x: int
    y: int
    width: int
    height: int

    def __post_init__(self) -> None:
        for name in ("x", "y", "width", "height"):
            value = getattr(self, name)
            if type(value) is not int:
                raise TypeError(f"{name} must be an integer")
        if self.x < 0 or self.y < 0:
            raise ValueError("crop origin must be non-negative")
        if self.width <= 0 or self.height <= 0:
            raise ValueError("crop dimensions must be positive")


@dataclass(frozen=True, slots=True)
class ImageToScreenMapping:
    """Declared affine correspondence from image to screen pixel centers.

    The six coefficients represent:
        screen_x = m11 * image_x + m12 * image_y + offset_x
        screen_y = m21 * image_x + m22 * image_y + offset_y

    Coordinates use pixel-center semantics. This value records a mapping; it
    does not execute it or prove that the mapping was measured correctly.
    """

    m11: float
    m12: float
    m21: float
    m22: float
    offset_x: float
    offset_y: float
    screen_origin: ScreenOrigin

    def __post_init__(self) -> None:
        for name in ("m11", "m12", "m21", "m22", "offset_x", "offset_y"):
            _finite_number(getattr(self, name), name)
        if not isinstance(self.screen_origin, str) or self.screen_origin not in _ORIGINS:
            raise ValueError(f"unsupported screen_origin: {self.screen_origin!r}")
        determinant = self.m11 * self.m22 - self.m12 * self.m21
        if not math.isfinite(determinant) or determinant == 0:
            raise ValueError("image-to-screen mapping must be finite and invertible")


@dataclass(frozen=True, slots=True)
class VisualFrame:
    """One immutable pixel snapshot tied to a target and explicit capture clocks.

    width/height describe the stored pixel payload before applying rotation.
    row_stride is the byte distance between row starts and may include padding.
    The payload length must equal row_stride * height. No implicit pixel-format
    conversion, row repacking, copying, or coordinate transform is performed.
    """

    frame_id: str
    target_id: str
    captured_at: datetime
    monotonic_time_ns: int
    monotonic_clock_id: str
    width: int
    height: int
    pixel_format: PixelFormat
    color_space: ColorSpace
    row_stride: int
    rotation_degrees: RotationDegrees
    image_origin: ImageOrigin
    image_to_screen: ImageToScreenMapping
    pixels: bytes
    display_id: str | None = None
    crop: FrameCrop | None = None

    def __post_init__(self) -> None:
        for name in ("frame_id", "target_id", "monotonic_clock_id"):
            _non_empty_text(getattr(self, name), name)
        if self.display_id is not None:
            _non_empty_text(self.display_id, "display_id")
        if not isinstance(self.captured_at, datetime):
            raise TypeError("captured_at must be a datetime")
        if self.captured_at.tzinfo is None or self.captured_at.utcoffset() is None:
            raise ValueError("captured_at must be timezone-aware")
        for name in ("monotonic_time_ns", "width", "height", "row_stride"):
            value = getattr(self, name)
            if type(value) is not int:
                raise TypeError(f"{name} must be an integer")
        if self.monotonic_time_ns < 0:
            raise ValueError("monotonic_time_ns must be non-negative")
        if self.width <= 0 or self.height <= 0:
            raise ValueError("frame dimensions must be positive")
        if not isinstance(self.pixel_format, str) or self.pixel_format not in _PIXEL_FORMATS:
            raise ValueError(f"unsupported pixel_format: {self.pixel_format!r}")
        if not isinstance(self.color_space, str) or self.color_space not in _COLOR_SPACES:
            raise ValueError(f"unsupported color_space: {self.color_space!r}")
        if self.pixel_format == "GRAY8" and self.color_space != "GRAY":
            raise ValueError("GRAY8 requires the GRAY color space")
        if self.pixel_format != "GRAY8" and self.color_space == "GRAY":
            raise ValueError("RGB/BGR pixel formats require a color RGB color space")
        if type(self.rotation_degrees) is not int or self.rotation_degrees not in _ROTATIONS:
            raise ValueError(f"unsupported rotation_degrees: {self.rotation_degrees!r}")
        if not isinstance(self.image_origin, str) or self.image_origin not in _ORIGINS:
            raise ValueError(f"unsupported image_origin: {self.image_origin!r}")
        if not isinstance(self.image_to_screen, ImageToScreenMapping):
            raise TypeError("image_to_screen must be an ImageToScreenMapping")
        if not isinstance(self.pixels, bytes):
            raise TypeError("pixels must be one immutable bytes snapshot")
        if self.crop is not None and not isinstance(self.crop, FrameCrop):
            raise TypeError("crop must be a FrameCrop when supplied")
        if self.crop is not None and (
            self.crop.x + self.crop.width > self.width
            or self.crop.y + self.crop.height > self.height
        ):
            raise ValueError("crop rectangle must be contained in the source frame")

        minimum_stride = self.width * _PIXEL_CHANNELS[self.pixel_format]
        if self.row_stride < minimum_stride:
            raise ValueError("row_stride is smaller than the encoded pixel row")
        expected_length = self.row_stride * self.height
        if len(self.pixels) != expected_length:
            raise ValueError(
                "pixel payload length must equal row_stride multiplied by height"
            )
