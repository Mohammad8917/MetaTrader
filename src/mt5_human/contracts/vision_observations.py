"""Typed, platform-neutral schemas for visual observations of one frame.

This module carries evidence-derived candidates only. It does not acquire or
decode images, run OCR/detectors, interpret market values, calibrate axes,
identify chart objects, decide readiness, or authorize interaction.

Pixel conventions:
- PixelPoint coordinates identify pixel centers: 0 <= x < width, 0 <= y < height.
- PixelRect uses half-open pixel-edge bounds [x, x + width) x [y, y + height).
- All geometry is in the unrotated source-frame pixel coordinate space.
- Rotation, crop and image-to-screen mapping remain explicit on FrameReference;
  this module does not apply them or convert coordinates.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import datetime
from typing import Literal, TypeAlias


ObservationState: TypeAlias = Literal[
    "complete", "partial", "unknown", "unsupported", "failed"
]
UncertaintyState: TypeAlias = Literal["known", "unknown", "not_assessed"]
PixelAxis: TypeAlias = Literal["horizontal", "vertical"]
ChartRegionKind: TypeAlias = Literal[
    "chart_pane",
    "plot_viewport",
    "price_axis",
    "time_axis",
    "toolbar",
    "tabs",
    "legend",
    "subwindow",
    "other",
]
AxisKind: TypeAlias = Literal["price", "time"]
TextReadability: TypeAlias = Literal["readable", "partial", "unreadable", "unknown"]
CandleDirection: TypeAlias = Literal["up", "down", "unknown"]


def _non_empty(value: object, name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


def _finite(value: object, name: str) -> None:
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be an int or float, not bool or another type")
    try:
        valid = math.isfinite(float(value))
    except OverflowError:
        valid = False
    if not valid:
        raise ValueError(f"{name} must be finite")


def _tuple(name: str, value: object) -> None:
    if not isinstance(value, tuple):
        raise TypeError(f"{name} must be a tuple")


def _aware(value: object, name: str) -> None:
    if not isinstance(value, datetime):
        raise TypeError(f"{name} must be a datetime")
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError(f"{name} must be timezone-aware")


@dataclass(frozen=True, slots=True)
class FrameReference:
    """Identity and geometry facts needed to interpret frame-local evidence."""

    frame_id: str
    target_id: str
    captured_at: datetime
    monotonic_time_ns: int
    monotonic_clock_id: str
    width: int
    height: int
    rotation_degrees: Literal[0, 90, 180, 270]
    image_origin: Literal["top_left", "bottom_left"]

    def __post_init__(self) -> None:
        for name in ("frame_id", "target_id", "monotonic_clock_id"):
            _non_empty(getattr(self, name), name)
        _aware(self.captured_at, "captured_at")
        for name in ("monotonic_time_ns", "width", "height"):
            if type(getattr(self, name)) is not int:
                raise TypeError(f"{name} must be an integer")
        if self.monotonic_time_ns < 0 or self.width <= 0 or self.height <= 0:
            raise ValueError("monotonic time must be non-negative and dimensions positive")
        if type(self.rotation_degrees) is not int or self.rotation_degrees not in (0, 90, 180, 270):
            raise ValueError("rotation_degrees must be 0, 90, 180 or 270")
        if self.image_origin not in ("top_left", "bottom_left"):
            raise ValueError("unsupported image_origin")


@dataclass(frozen=True, slots=True)
class PixelPoint:
    """A point in unrotated source-frame pixel-center coordinates."""

    x: float
    y: float

    def __post_init__(self) -> None:
        _finite(self.x, "x")
        _finite(self.y, "y")

    def validate_for(self, frame: FrameReference) -> None:
        if not (0 <= self.x < frame.width and 0 <= self.y < frame.height):
            raise ValueError("pixel-center point must lie inside the source frame")


@dataclass(frozen=True, slots=True)
class PixelRect:
    """A positive half-open rectangle in source-frame pixel-edge coordinates."""

    x: float
    y: float
    width: float
    height: float

    def __post_init__(self) -> None:
        for name in ("x", "y", "width", "height"):
            _finite(getattr(self, name), name)
        if self.x < 0 or self.y < 0 or self.width <= 0 or self.height <= 0:
            raise ValueError("rectangle origin must be non-negative and size positive")
        if not math.isfinite(self.x + self.width) or not math.isfinite(self.y + self.height):
            raise ValueError("rectangle edges must be finite")

    def validate_for(self, frame: FrameReference) -> None:
        if self.x + self.width > frame.width or self.y + self.height > frame.height:
            raise ValueError("pixel rectangle must be contained in the source frame")


@dataclass(frozen=True, slots=True)
class ConfidenceEvidence:
    """Detector score with explicit scale semantics; never presumed probability."""

    value: float | None
    scale_id: str
    scale_version: str
    semantics_id: str
    semantics_version: str
    lower_bound: float
    upper_bound: float
    calibration_id: str | None = None
    calibration_version: str | None = None

    def __post_init__(self) -> None:
        for name in ("scale_id", "scale_version", "semantics_id", "semantics_version"):
            _non_empty(getattr(self, name), name)
        _finite(self.lower_bound, "lower_bound")
        _finite(self.upper_bound, "upper_bound")
        if self.lower_bound >= self.upper_bound:
            raise ValueError("confidence score bounds must be strictly increasing")
        if self.value is not None:
            _finite(self.value, "value")
            if not self.lower_bound <= self.value <= self.upper_bound:
                raise ValueError("confidence score must lie within its declared scale")
        if (self.calibration_id is None) != (self.calibration_version is None):
            raise ValueError("calibration identity and version must be supplied together")
        if self.calibration_id is not None:
            _non_empty(self.calibration_id, "calibration_id")
            _non_empty(self.calibration_version, "calibration_version")


@dataclass(frozen=True, slots=True)
class PixelUncertainty:
    """Axis-aligned pixel error bounds, not standard deviation or probability."""

    state: UncertaintyState
    x_radius_px: float | None = None
    y_radius_px: float | None = None
    method_id: str | None = None
    method_version: str | None = None

    def __post_init__(self) -> None:
        if self.state not in ("known", "unknown", "not_assessed"):
            raise ValueError("unsupported uncertainty state")
        values_present = self.x_radius_px is not None or self.y_radius_px is not None
        method_present = self.method_id is not None or self.method_version is not None
        if self.state == "known":
            if self.x_radius_px is None or self.y_radius_px is None:
                raise ValueError("known uncertainty requires both pixel radii")
            _finite(self.x_radius_px, "x_radius_px")
            _finite(self.y_radius_px, "y_radius_px")
            if self.x_radius_px < 0 or self.y_radius_px < 0:
                raise ValueError("pixel uncertainty radii must be non-negative")
            if self.method_id is None or self.method_version is None:
                raise ValueError("known uncertainty requires method identity and version")
            _non_empty(self.method_id, "method_id")
            _non_empty(self.method_version, "method_version")
        elif values_present or method_present:
            raise ValueError("unknown or unassessed uncertainty must not imply measured bounds")


@dataclass(frozen=True, slots=True)
class ObservationSource:
    """Identity of the producer and optional region used for one observation."""

    detector_id: str
    detector_version: str
    candidate_id: str
    candidate_revision: str
    source_region_id: str | None = None

    def __post_init__(self) -> None:
        _non_empty(self.detector_id, "detector_id")
        _non_empty(self.detector_version, "detector_version")
        _non_empty(self.candidate_id, "candidate_id")
        _non_empty(self.candidate_revision, "candidate_revision")
        if self.source_region_id is not None:
            _non_empty(self.source_region_id, "source_region_id")


@dataclass(frozen=True, slots=True)
class ObservationStatus:
    """Explicit result state and stable reason codes for one typed observation."""

    state: ObservationState
    reason_codes: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        _tuple("reason_codes", self.reason_codes)
        if self.state not in ("complete", "partial", "unknown", "unsupported", "failed"):
            raise ValueError("unsupported observation state")
        for code in self.reason_codes:
            _non_empty(code, "reason code")
        if len(self.reason_codes) != len(set(self.reason_codes)):
            raise ValueError("observation reason codes must be unique")
        if self.state != "complete" and not self.reason_codes:
            raise ValueError("non-complete observations require at least one reason code")


@dataclass(frozen=True, slots=True)
class ChartPresenceObservation:
    source: ObservationSource
    status: ObservationStatus
    is_chart: bool | None
    candidate_bounds: PixelRect | None
    confidence: ConfidenceEvidence
    uncertainty: PixelUncertainty

    def __post_init__(self) -> None:
        if self.is_chart is not None and type(self.is_chart) is not bool:
            raise TypeError("is_chart must be bool or None")
        if self.is_chart is True and self.candidate_bounds is None:
            raise ValueError("positive chart candidate requires bounds")
        if self.is_chart is False and self.candidate_bounds is not None:
            raise ValueError("negative chart result must not carry candidate bounds")
        if self.is_chart is None and self.status.state == "complete":
            raise ValueError("unknown chart presence cannot have complete status")


@dataclass(frozen=True, slots=True)
class RegionObservation:
    source: ObservationSource
    status: ObservationStatus
    region_id: str
    region_kind: ChartRegionKind
    bounds: PixelRect
    confidence: ConfidenceEvidence
    uncertainty: PixelUncertainty

    def __post_init__(self) -> None:
        _non_empty(self.region_id, "region_id")
        if self.region_kind not in (
            "chart_pane", "plot_viewport", "price_axis", "time_axis",
            "toolbar", "tabs", "legend", "subwindow", "other",
        ):
            raise ValueError("unsupported chart region kind")


@dataclass(frozen=True, slots=True)
class LayoutObservation:
    source: ObservationSource
    status: ObservationStatus
    region_ids: tuple[str, ...]
    confidence: ConfidenceEvidence
    uncertainty: PixelUncertainty

    def __post_init__(self) -> None:
        _tuple("region_ids", self.region_ids)
        for region_id in self.region_ids:
            _non_empty(region_id, "region_id")
        if len(self.region_ids) != len(set(self.region_ids)):
            raise ValueError("layout region IDs must be unique")


@dataclass(frozen=True, slots=True)
class ViewportObservation:
    source: ObservationSource
    status: ObservationStatus
    region_id: str
    bounds: PixelRect
    confidence: ConfidenceEvidence
    uncertainty: PixelUncertainty

    def __post_init__(self) -> None:
        _non_empty(self.region_id, "region_id")


@dataclass(frozen=True, slots=True)
class TextObservation:
    """Raw OCR output only; parsed semantic values belong to a later boundary."""

    source: ObservationSource
    status: ObservationStatus
    raw_text: str
    bounds: PixelRect
    readability: TextReadability
    confidence: ConfidenceEvidence
    uncertainty: PixelUncertainty

    def __post_init__(self) -> None:
        if not isinstance(self.raw_text, str):
            raise TypeError("raw_text must remain a string")
        if self.readability not in ("readable", "partial", "unreadable", "unknown"):
            raise ValueError("unsupported text readability state")
        if self.readability == "unreadable" and self.raw_text:
            raise ValueError("unreadable text must not contain fabricated text")


@dataclass(frozen=True, slots=True)
class AxisLabelObservation:
    """Raw axis-label candidate; does not parse price or timestamp semantics."""

    source: ObservationSource
    status: ObservationStatus
    axis: AxisKind
    raw_text: str
    label_bounds: PixelRect
    tick_position: PixelPoint
    confidence: ConfidenceEvidence
    uncertainty: PixelUncertainty

    def __post_init__(self) -> None:
        if self.axis not in ("price", "time"):
            raise ValueError("axis must be price or time")
        if not isinstance(self.raw_text, str):
            raise TypeError("raw_text must remain a string")


@dataclass(frozen=True, slots=True)
class CandleObservation:
    """Image-derived candle geometry; never an OHLC or market-data record."""

    source: ObservationSource
    status: ObservationStatus
    body_bounds: PixelRect
    upper_wick_tip: PixelPoint | None
    lower_wick_tip: PixelPoint | None
    direction: CandleDirection
    confidence: ConfidenceEvidence
    uncertainty: PixelUncertainty

    def __post_init__(self) -> None:
        if self.direction not in ("up", "down", "unknown"):
            raise ValueError("unsupported candle direction hypothesis")


@dataclass(frozen=True, slots=True)
class DrawingTypeHypothesis:
    kind: str
    confidence: ConfidenceEvidence

    def __post_init__(self) -> None:
        _non_empty(self.kind, "kind")


@dataclass(frozen=True, slots=True)
class NamedPixelPoint:
    name: str
    point: PixelPoint

    def __post_init__(self) -> None:
        _non_empty(self.name, "name")


@dataclass(frozen=True, slots=True)
class DrawingObjectObservation:
    """Visual drawing candidate; never canonical object identity or ownership."""

    source: ObservationSource
    status: ObservationStatus
    type_hypotheses: tuple[DrawingTypeHypothesis, ...]
    bounds: PixelRect | None
    keypoints: tuple[NamedPixelPoint, ...]
    confidence: ConfidenceEvidence
    uncertainty: PixelUncertainty

    def __post_init__(self) -> None:
        _tuple("type_hypotheses", self.type_hypotheses)
        _tuple("keypoints", self.keypoints)
        if len({item.kind for item in self.type_hypotheses}) != len(self.type_hypotheses):
            raise ValueError("drawing type hypotheses must have unique kinds")
        if len({item.name for item in self.keypoints}) != len(self.keypoints):
            raise ValueError("drawing keypoint names must be unique")


@dataclass(frozen=True, slots=True)
class ToolbarControlHypothesis:
    control_kind: str
    confidence: ConfidenceEvidence

    def __post_init__(self) -> None:
        _non_empty(self.control_kind, "control_kind")


@dataclass(frozen=True, slots=True)
class ToolbarObservation:
    source: ObservationSource
    status: ObservationStatus
    bounds: PixelRect
    control_hypotheses: tuple[ToolbarControlHypothesis, ...]
    confidence: ConfidenceEvidence
    uncertainty: PixelUncertainty

    def __post_init__(self) -> None:
        _tuple("control_hypotheses", self.control_hypotheses)


@dataclass(frozen=True, slots=True)
class ImageQualityMetric:
    metric_id: str
    value: float
    unit: str
    method_id: str
    method_version: str

    def __post_init__(self) -> None:
        for name in ("metric_id", "unit", "method_id", "method_version"):
            _non_empty(getattr(self, name), name)
        _finite(self.value, "value")


@dataclass(frozen=True, slots=True)
class ImageQualityObservation:
    source: ObservationSource
    status: ObservationStatus
    metrics: tuple[ImageQualityMetric, ...]
    limitation_codes: tuple[str, ...]

    def __post_init__(self) -> None:
        _tuple("metrics", self.metrics)
        _tuple("limitation_codes", self.limitation_codes)
        metric_ids = tuple(item.metric_id for item in self.metrics)
        if len(metric_ids) != len(set(metric_ids)):
            raise ValueError("image quality metric IDs must be unique")
        for code in self.limitation_codes:
            _non_empty(code, "limitation code")


VisionObservation: TypeAlias = (
    ChartPresenceObservation
    | RegionObservation
    | LayoutObservation
    | ViewportObservation
    | TextObservation
    | AxisLabelObservation
    | CandleObservation
    | DrawingObjectObservation
    | ToolbarObservation
    | ImageQualityObservation
)


@dataclass(frozen=True, slots=True)
class VisionObservationEnvelope:
    """One typed Vision result set bound to exactly one immutable frame identity."""

    observation_id: str
    observation_revision: str
    frame: FrameReference
    emitted_at: datetime
    emission_clock_id: str
    status: ObservationStatus
    chart_presence: tuple[ChartPresenceObservation, ...] = ()
    regions: tuple[RegionObservation, ...] = ()
    layouts: tuple[LayoutObservation, ...] = ()
    viewports: tuple[ViewportObservation, ...] = ()
    text: tuple[TextObservation, ...] = ()
    axis_labels: tuple[AxisLabelObservation, ...] = ()
    candles: tuple[CandleObservation, ...] = ()
    drawing_objects: tuple[DrawingObjectObservation, ...] = ()
    toolbars: tuple[ToolbarObservation, ...] = ()
    image_quality: tuple[ImageQualityObservation, ...] = ()

    def __post_init__(self) -> None:
        _non_empty(self.observation_id, "observation_id")
        _non_empty(self.observation_revision, "observation_revision")
        _aware(self.emitted_at, "emitted_at")
        _non_empty(self.emission_clock_id, "emission_clock_id")
        for name in (
            "chart_presence", "regions", "layouts", "viewports", "text",
            "axis_labels", "candles", "drawing_objects", "toolbars", "image_quality",
        ):
            _tuple(name, getattr(self, name))
        records: tuple[VisionObservation, ...] = (
            self.chart_presence + self.regions + self.layouts + self.viewports
            + self.text + self.axis_labels + self.candles + self.drawing_objects
            + self.toolbars + self.image_quality
        )
        candidate_ids = tuple(item.source.candidate_id for item in records)
        if len(candidate_ids) != len(set(candidate_ids)):
            raise ValueError("candidate IDs must be unique within one observation envelope")
        if not records and self.status.state == "complete":
            raise ValueError("an empty observation envelope cannot be complete")
        if self.status.state == "complete" and any(item.status.state != "complete" for item in records):
            raise ValueError("complete envelope cannot contain non-complete observations")
        for item in self.chart_presence:
            if item.candidate_bounds is not None:
                item.candidate_bounds.validate_for(self.frame)
        for item in self.regions:
            item.bounds.validate_for(self.frame)
        for item in self.viewports:
            item.bounds.validate_for(self.frame)
        for item in self.text:
            item.bounds.validate_for(self.frame)
        for item in self.axis_labels:
            item.label_bounds.validate_for(self.frame)
            item.tick_position.validate_for(self.frame)
        for item in self.candles:
            item.body_bounds.validate_for(self.frame)
            if item.upper_wick_tip is not None:
                item.upper_wick_tip.validate_for(self.frame)
            if item.lower_wick_tip is not None:
                item.lower_wick_tip.validate_for(self.frame)
        for item in self.drawing_objects:
            if item.bounds is not None:
                item.bounds.validate_for(self.frame)
            for keypoint in item.keypoints:
                keypoint.point.validate_for(self.frame)
        for item in self.toolbars:
            item.bounds.validate_for(self.frame)
