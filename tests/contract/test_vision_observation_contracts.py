"""Contract tests for typed visual observations and frame provenance."""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timedelta, timezone

from mt5_human.contracts.vision_observations import (
    AxisLabelObservation,
    CandleObservation,
    ChartPresenceObservation,
    ConfidenceEvidence,
    DrawingObjectObservation,
    DrawingTypeHypothesis,
    FrameReference,
    ImageQualityMetric,
    ImageQualityObservation,
    LayoutObservation,
    NamedPixelPoint,
    ObservationSource,
    ObservationStatus,
    PixelPoint,
    PixelRect,
    PixelUncertainty,
    RegionObservation,
    TextObservation,
    ToolbarControlHypothesis,
    ToolbarObservation,
    VisionObservationEnvelope,
    ViewportObservation,
)


class VisionObservationContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.captured = datetime(2026, 12, 27, 8, 0, tzinfo=timezone.utc)
        self.frame = FrameReference(
            "frame-1", "target-1", self.captured, 1234, "clock-session-1",
            640, 480, 0, "top_left",
        )
        self.source = ObservationSource("detector.chart-region", "2.1", "candidate-1", "r1", "pane-1")
        self.confidence = ConfidenceEvidence(
            0.8, "detector-score", "1", "raw-detector-score", "2",
            0.0, 1.0,
        )
        self.uncertainty = PixelUncertainty("unknown")

    def envelope(self, **overrides: object) -> VisionObservationEnvelope:
        values: dict[str, object] = {
            "observation_id": "obs-1",
            "observation_revision": "r1",
            "frame": self.frame,
            "emitted_at": self.captured + timedelta(milliseconds=10),
            "emission_clock_id": "application-clock-session-1",
            "status": ObservationStatus("unknown", ("no-observations",)),
        }
        values.update(overrides)
        return VisionObservationEnvelope(**values)  # type: ignore[arg-type]

    def test_frame_reference_requires_clock_and_timezone_provenance(self) -> None:
        with self.assertRaises(ValueError):
            FrameReference("f", "t", datetime(2026, 1, 1), 1, "clock", 2, 2, 0, "top_left")
        with self.assertRaises(ValueError):
            FrameReference("f", "t", self.captured, -1, "clock", 2, 2, 0, "top_left")

    def test_pixel_point_uses_pixel_centers_and_frame_bounds(self) -> None:
        PixelPoint(639.0, 479.0).validate_for(self.frame)
        with self.assertRaises(ValueError):
            PixelPoint(640.0, 1.0).validate_for(self.frame)
        with self.assertRaises(ValueError):
            PixelPoint(float("nan"), 1.0)

    def test_pixel_rectangle_uses_half_open_edges_and_frame_bounds(self) -> None:
        PixelRect(0, 0, 640, 480).validate_for(self.frame)
        with self.assertRaises(ValueError):
            PixelRect(639, 0, 2, 1).validate_for(self.frame)
        with self.assertRaises(ValueError):
            PixelRect(1, 1, 0, 2)

    def test_confidence_score_requires_explicit_scale_and_is_not_assumed_probability(self) -> None:
        score = ConfidenceEvidence(12.0, "raw-score", "v1", "edge-strength", "v2", 0.0, 20.0)
        self.assertEqual(score.value, 12.0)
        with self.assertRaises(ValueError):
            ConfidenceEvidence(21.0, "raw-score", "v1", "edge-strength", "v2", 0.0, 20.0)
        with self.assertRaises(ValueError):
            ConfidenceEvidence(0.5, "score", "1", "meaning", "1", 0.0, 1.0, "calibration-only")

    def test_known_uncertainty_requires_bounded_method_evidence(self) -> None:
        known = PixelUncertainty("known", 1.5, 2.0, "edge-localization", "1")
        self.assertEqual(known.x_radius_px, 1.5)
        with self.assertRaises(ValueError):
            PixelUncertainty("known", 1.0, None, "method", "1")
        with self.assertRaises(ValueError):
            PixelUncertainty("unknown", 1.0, 1.0)

    def test_non_complete_status_requires_reason_codes(self) -> None:
        self.assertEqual(ObservationStatus("partial", ("clipped",)).state, "partial")
        with self.assertRaises(ValueError):
            ObservationStatus("partial")

    def test_chart_presence_does_not_conflate_unknown_with_negative(self) -> None:
        positive = ChartPresenceObservation(
            self.source, ObservationStatus("complete"), True,
            PixelRect(10, 10, 300, 200), self.confidence, self.uncertainty,
        )
        negative = ChartPresenceObservation(
            self.source, ObservationStatus("complete"), False,
            None, self.confidence, self.uncertainty,
        )
        self.assertTrue(positive.is_chart)
        self.assertFalse(negative.is_chart)
        with self.assertRaises(ValueError):
            ChartPresenceObservation(
                self.source, ObservationStatus("unknown", ("not-observable",)),
                None, None, self.confidence, self.uncertainty,
            ).__class__(
                self.source, ObservationStatus("complete"), None, None,
                self.confidence, self.uncertainty,
            )

    def test_region_and_layout_are_distinct_typed_observations(self) -> None:
        region = RegionObservation(
            self.source, ObservationStatus("complete"), "price-axis-1",
            "price_axis", PixelRect(600, 0, 40, 440), self.confidence,
            self.uncertainty,
        )
        layout = LayoutObservation(
            self.source, ObservationStatus("complete"), ("price-axis-1",),
            self.confidence, self.uncertainty,
        )
        self.assertEqual(region.region_kind, "price_axis")
        self.assertEqual(layout.region_ids, ("price-axis-1",))
        with self.assertRaises(ValueError):
            LayoutObservation(
                self.source, ObservationStatus("complete"),
                ("same", "same"), self.confidence, self.uncertainty,
            )

    def test_viewport_bounds_are_checked_against_exact_frame(self) -> None:
        viewport = ViewportObservation(
            self.source, ObservationStatus("complete"), "plot-1",
            PixelRect(20, 20, 580, 400), self.confidence, self.uncertainty,
        )
        self.envelope(viewports=(viewport,))
        with self.assertRaises(ValueError):
            self.envelope(viewports=(ViewportObservation(
                self.source, ObservationStatus("complete"), "plot-1",
                PixelRect(20, 20, 700, 400), self.confidence, self.uncertainty,
            ),))

    def test_text_observation_preserves_raw_text_and_readability(self) -> None:
        text = TextObservation(
            self.source, ObservationStatus("partial", ("low-contrast",)),
            " 1,234.50 ", PixelRect(600, 20, 35, 12), "partial",
            self.confidence, self.uncertainty,
        )
        self.assertEqual(text.raw_text, " 1,234.50 ")
        with self.assertRaises(ValueError):
            TextObservation(
                self.source, ObservationStatus("complete"), "invented",
                PixelRect(0, 0, 10, 10), "unreadable",
                self.confidence, self.uncertainty,
            )

    def test_axis_label_keeps_price_or_time_text_unparsed(self) -> None:
        label = AxisLabelObservation(
            self.source, ObservationStatus("complete"), "time",
            "2026.12.27 08:00", PixelRect(10, 450, 90, 15),
            PixelPoint(55, 447), self.confidence, self.uncertainty,
        )
        self.assertEqual(label.raw_text, "2026.12.27 08:00")
        self.assertEqual(label.axis, "time")

    def test_candle_geometry_is_not_an_ohlc_contract(self) -> None:
        candle = CandleObservation(
            self.source, ObservationStatus("complete"),
            PixelRect(10, 10, 5, 20), PixelPoint(12, 5), PixelPoint(12, 35),
            "up", self.confidence, self.uncertainty,
        )
        self.assertEqual(candle.direction, "up")

    def test_drawing_candidate_does_not_require_identity_or_ownership(self) -> None:
        candidate = DrawingObjectObservation(
            self.source, ObservationStatus("partial", ("occluded",)),
            (DrawingTypeHypothesis("trendline", self.confidence),),
            None, (NamedPixelPoint("endpoint_a", PixelPoint(10, 10)),),
            self.confidence, self.uncertainty,
        )
        self.assertIsNone(candidate.bounds)
        with self.assertRaises(ValueError):
            DrawingObjectObservation(
                self.source, ObservationStatus("complete"),
                (DrawingTypeHypothesis("line", self.confidence),
                 DrawingTypeHypothesis("line", self.confidence)),
                None, (), self.confidence, self.uncertainty,
            )

    def test_toolbar_observation_is_candidate_only(self) -> None:
        toolbar = ToolbarObservation(
            self.source, ObservationStatus("complete"),
            PixelRect(0, 0, 640, 30),
            (ToolbarControlHypothesis("trendline_tool", self.confidence),),
            self.confidence, self.uncertainty,
        )
        self.assertEqual(toolbar.control_hypotheses[0].control_kind, "trendline_tool")

    def test_image_quality_metrics_have_method_and_units(self) -> None:
        quality = ImageQualityObservation(
            self.source, ObservationStatus("partial", ("blur-detected",)),
            (ImageQualityMetric("blur", 0.42, "score", "laplacian-variance", "1"),),
            ("blur-detected",),
        )
        self.assertEqual(quality.metrics[0].unit, "score")
        with self.assertRaises(ValueError):
            ImageQualityMetric("", 1.0, "score", "method", "1")

    def test_emission_time_keeps_its_own_clock_identity(self) -> None:
        envelope = self.envelope(
            emitted_at=self.captured - timedelta(seconds=1),
            emission_clock_id="different-wall-clock-domain",
        )
        self.assertEqual(envelope.emission_clock_id, "different-wall-clock-domain")
        with self.assertRaises(ValueError):
            self.envelope(emission_clock_id=" ")

    def test_empty_observation_envelope_cannot_claim_complete(self) -> None:
        with self.assertRaises(ValueError):
            self.envelope(status=ObservationStatus("complete"))

    def test_complete_envelope_cannot_contain_partial_observation(self) -> None:
        partial_region = RegionObservation(
            self.source, ObservationStatus("partial", ("occluded",)), "pane",
            "chart_pane", PixelRect(0, 0, 100, 100), self.confidence,
            self.uncertainty,
        )
        with self.assertRaises(ValueError):
            self.envelope(status=ObservationStatus("complete"), regions=(partial_region,))

    def test_envelope_requires_immutable_tuple_collections(self) -> None:
        with self.assertRaises(TypeError):
            self.envelope(text=[])  # type: ignore[arg-type]

    def test_candidate_identity_is_revisioned_and_unique_within_envelope(self) -> None:
        first = RegionObservation(
            self.source, ObservationStatus("complete"), "pane-a",
            "chart_pane", PixelRect(0, 0, 100, 100), self.confidence,
            self.uncertainty,
        )
        duplicate_source = ObservationSource(
            "detector.chart-region", "2.1", "candidate-1", "r1", "pane-b"
        )
        second = RegionObservation(
            duplicate_source, ObservationStatus("complete"), "pane-b",
            "chart_pane", PixelRect(100, 0, 100, 100), self.confidence,
            self.uncertainty,
        )
        with self.assertRaises(ValueError):
            self.envelope(regions=(first, second))

    def test_envelope_is_immutable(self) -> None:
        envelope = self.envelope()
        with self.assertRaises(FrozenInstanceError):
            envelope.observation_id = "changed"  # type: ignore[misc]

    def test_envelope_validates_every_typed_geometry_against_same_frame(self) -> None:
        region = RegionObservation(
            self.source, ObservationStatus("complete"), "pane",
            "chart_pane", PixelRect(0, 0, 100, 100), self.confidence,
            self.uncertainty,
        )
        self.envelope(regions=(region,))
        bad = RegionObservation(
            self.source, ObservationStatus("complete"), "pane",
            "chart_pane", PixelRect(0, 0, 700, 100), self.confidence,
            self.uncertainty,
        )
        with self.assertRaises(ValueError):
            self.envelope(regions=(bad,))

    def test_all_record_collections_are_tuple_only(self) -> None:
        with self.assertRaises(TypeError):
            self.envelope(axis_labels=[])  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
