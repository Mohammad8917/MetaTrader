"""Unit tests for the canonical Domain analysis-finding value model."""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError

from mt5_human.domain.analysis.finding import (
    AnalysisFinding,
    AnalysisScopeIdentity,
    ConfidenceMetadata,
    EvidenceIdentity,
    FindingIdentity,
    FindingProvenance,
    MeasureIdentity,
    MeasureReference,
    MethodIdentity,
    MethodParameter,
    ProvenanceFieldStatus,
    SourceObservationIdentity,
    TargetClaimIdentity,
)
from mt5_human.domain.market_data.price_series import (
    PriceSeriesIdentity,
    SourceRecordIdentity,
)
from mt5_human.domain.market_data.temporal import (
    SourceTimestamp,
    TemporalIntervalProvenance,
    TemporalProvenance,
)


class AnalysisFindingModelTests(unittest.TestCase):
    def setUp(self) -> None:
        self.identity = FindingIdentity("finding-swing-high-17", "r2")
        self.parent = FindingIdentity("finding-pivot-9", "r4")
        self.claim = TargetClaimIdentity("claim-eurusd-structure", "r1")
        self.method = MethodIdentity(
            "swing-pivot",
            "2.1",
            "structure",
            (MethodParameter("left_bars", 3, "bars"),),
        )
        self.measure = MeasureReference(
            "swing-prominence",
            "1.2",
            "domain.analysis.market_structure",
            "2.1",
            (MethodParameter("minimum_prominence", 0.0004, "price"),),
            "price",
            (MeasureIdentity("swing-range", "1.1"),),
        )
        self.series = PriceSeriesIdentity(
            "series-eurusd-m1",
            "r3",
            "instrument-eurusd",
            "r2",
            "timeframe-m1",
            "r1",
            "visual-source",
            "r1",
            "price",
        )
        self.record = SourceRecordIdentity(
            "visual-source", "r1", "frame-31", "r1"
        )
        self.temporal = TemporalProvenance(
            event_time=SourceTimestamp(
                __import__("datetime").datetime(2026, 6, 1, 10, tzinfo=__import__("datetime").timezone.utc),
                "exchange-clock", "UTC", None, 0,
            ),
            observation_time=SourceTimestamp(
                __import__("datetime").datetime(2026, 6, 1, 10, 0, 1, tzinfo=__import__("datetime").timezone.utc),
                "capture-clock", "UTC", None, 0,
            ),
            reference_interval=TemporalIntervalProvenance(
                SourceTimestamp(__import__("datetime").datetime(2026, 6, 1, 10, tzinfo=__import__("datetime").timezone.utc)),
                SourceTimestamp(__import__("datetime").datetime(2026, 6, 1, 10, 1, tzinfo=__import__("datetime").timezone.utc)),
            ),
        )

    def test_finding_preserves_claim_method_measure_and_parent_revisions(self) -> None:
        provenance = FindingProvenance(
            (SourceObservationIdentity("vision_observation", "vision-31", "r5", "swing.high"),),
            (EvidenceIdentity("visual_frame", "frame-31", "r1", "chart-pane-1/candle-17"),),
            (self.record,),
            (self.series,),
            self.temporal,
            "complete",
            (ProvenanceFieldStatus("event_time", "present", None),),
            (),
        )
        finding = AnalysisFinding(
            self.identity,
            self.claim,
            AnalysisScopeIdentity(
                "instrument-eurusd", "r2", "timeframe-m1", "r1"
            ),
            "structure",
            "swing_high",
            self.method,
            (self.measure,),
            (self.parent,),
            provenance,
            None,
        )
        self.assertEqual(finding.identity.finding_revision, "r2")
        self.assertEqual(finding.target_claim.claim_revision, "r1")
        self.assertEqual(finding.scope.timeframe_revision, "r1")
        self.assertEqual(finding.method.parameters[0].value, 3)
        self.assertEqual(finding.measures[0].upstream_measures, (MeasureIdentity("swing-range", "1.1"),))
        self.assertEqual(finding.parent_findings, (self.parent,))
        self.assertEqual(finding.provenance.temporal.event_time.source_clock_id, "exchange-clock")

    def test_input_series_with_different_instrument_or_timeframe_is_rejected(self) -> None:
        mismatched_series = PriceSeriesIdentity(
            "series-gbpusd-m5", "r1", "instrument-gbpusd", "r1",
            "timeframe-m5", "r1", "visual-source", "r1", "price",
        )
        provenance = FindingProvenance(
            (), (), (), (mismatched_series,), TemporalProvenance(),
            "complete", (), (),
        )
        with self.assertRaises(ValueError):
            AnalysisFinding(
                self.identity,
                self.claim,
                AnalysisScopeIdentity(
                    "instrument-eurusd", "r2", "timeframe-m1", "r1"
                ),
                "structure", "swing_high", self.method, (), (), provenance, None,
            )

    def test_incomplete_and_redacted_provenance_remain_explicit(self) -> None:
        provenance = FindingProvenance(
            (), (), (), (), TemporalProvenance(), "unknown",
            (
                ProvenanceFieldStatus("event_time", "absent", "EVENT_TIME_MISSING"),
                ProvenanceFieldStatus("source_timezone_id", "redacted", "PRIVACY_POLICY"),
                ProvenanceFieldStatus("source_clock_id", "unknown", None),
                ProvenanceFieldStatus("optional_field", "not_applicable", None),
            ),
            ("LINEAGE_MISSING_SOURCE",),
        )
        self.assertEqual(provenance.completeness, "unknown")
        self.assertEqual(
            {item.state for item in provenance.field_states},
            {"absent", "redacted", "unknown", "not_applicable"},
        )

    def test_confidence_requires_semantics_and_finite_values(self) -> None:
        confidence = ConfidenceMetadata(
            0.73, "structure-v2", "swing-quality", "2", "calibration-q2", "3"
        )
        self.assertEqual(confidence.semantics_version, "2")
        with self.assertRaises(ValueError):
            ConfidenceMetadata(float("nan"), "scale", "semantics", "1", None, None)
        with self.assertRaises(ValueError):
            ConfidenceMetadata(0.7, "scale", "semantics", "1", "calibration", None)

    def test_method_parameter_names_must_be_unique(self) -> None:
        with self.assertRaises(ValueError):
            MethodIdentity(
                "method", "1", "family",
                (MethodParameter("period", 5, "bars"), MethodParameter("period", 8, "bars")),
            )

    def test_mutable_collection_inputs_are_rejected(self) -> None:
        with self.assertRaises(TypeError):
            MethodIdentity("method", "1", "family", [])  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            FindingProvenance([], (), (), (), TemporalProvenance(), "unknown", (), ())  # type: ignore[arg-type]

    def test_blank_finding_identity_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            FindingIdentity("", "r1")

    def test_finding_identity_is_immutable(self) -> None:
        with self.assertRaises(FrozenInstanceError):
            self.identity.finding_id = "mutated"  # type: ignore[misc]


if __name__ == "__main__":
    unittest.main()
