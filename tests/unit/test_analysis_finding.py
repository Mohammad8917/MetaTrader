"""Unit tests for the canonical Domain analysis-finding value model."""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone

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
                datetime(2026, 6, 1, 10, tzinfo=timezone.utc),
                "exchange-clock", "UTC", None, 0,
            ),
            observation_time=SourceTimestamp(
                datetime(2026, 6, 1, 10, 0, 1, tzinfo=timezone.utc),
                "capture-clock", "UTC", None, 0,
            ),
            reference_interval=TemporalIntervalProvenance(
                SourceTimestamp(datetime(2026, 6, 1, 10, tzinfo=timezone.utc)),
                SourceTimestamp(datetime(2026, 6, 1, 10, 1, tzinfo=timezone.utc)),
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

    def test_domain_rejects_invalid_provenance_literal_values(self) -> None:
        with self.assertRaisesRegex(ValueError, "observation kind"):
            SourceObservationIdentity("invented", "obs", "r1", None)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "field state"):
            ProvenanceFieldStatus("price.high", "invented", None)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "completeness"):
            FindingProvenance(
                (), (), (), (), TemporalProvenance(), "invented", (), ()
            )  # type: ignore[arg-type]

    def test_provenance_rejects_duplicate_field_paths_and_missing_reasons(self) -> None:
        duplicate_fields = (
            ProvenanceFieldStatus("price.high", "present", None),
            ProvenanceFieldStatus("price.high", "unknown", "NOT_OBSERVED"),
        )
        with self.assertRaisesRegex(ValueError, "field paths must be unique"):
            FindingProvenance(
                (), (), (), (), TemporalProvenance(), "partial",
                duplicate_fields, (),
            )
        with self.assertRaisesRegex(ValueError, "reason codes must be unique"):
            FindingProvenance(
                (), (), (), (), TemporalProvenance(), "partial",
                (), ("SOURCE_MISSING", "SOURCE_MISSING"),
            )

    def test_method_parameter_rejects_non_finite_or_unsupported_scalars(self) -> None:
        for value in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "must be finite"):
                    MethodParameter("threshold", value, "price")
        with self.assertRaisesRegex(TypeError, "supported scalar"):
            MethodParameter("threshold", object(), None)  # type: ignore[arg-type]

    def test_confidence_rejects_boolean_and_non_numeric_values(self) -> None:
        with self.assertRaisesRegex(TypeError, "numeric scalar"):
            ConfidenceMetadata(True, "scale", "semantics", "1", None, None)  # type: ignore[arg-type]
        with self.assertRaisesRegex(TypeError, "numeric scalar"):
            ConfidenceMetadata("high", "scale", "semantics", "1", None, None)  # type: ignore[arg-type]

    def test_nested_collection_members_are_type_checked(self) -> None:
        with self.assertRaisesRegex(TypeError, r"parameters\[0\]"):
            MethodIdentity("method", "1", "family", (object(),))  # type: ignore[arg-type]
        with self.assertRaisesRegex(TypeError, r"upstream_measures\[0\]"):
            MeasureReference(
                "measure", "1", "owner", "1", (), "price", (object(),)
            )  # type: ignore[arg-type]
        with self.assertRaisesRegex(TypeError, r"source_observations\[0\]"):
            FindingProvenance(
                (object(),), (), (), (), TemporalProvenance(), "unknown", (), ()
            )  # type: ignore[arg-type]
        with self.assertRaisesRegex(TypeError, "temporal must be"):
            FindingProvenance((), (), (), (), object(), "unknown", (), ())  # type: ignore[arg-type]

    def test_finding_rejects_malformed_nested_references_before_access(self) -> None:
        valid_provenance = FindingProvenance(
            (), (), (), (), TemporalProvenance(), "complete", (), ()
        )
        args = (
            self.identity, self.claim,
            AnalysisScopeIdentity("instrument", "1", "timeframe", "1"),
            "structure", "swing", self.method, (), (), valid_provenance, None,
        )
        with self.assertRaisesRegex(TypeError, r"measures\[0\]"):
            AnalysisFinding(*args[:6], (object(),), *args[7:])  # type: ignore[arg-type]
        with self.assertRaisesRegex(TypeError, r"parent_findings\[0\]"):
            AnalysisFinding(*args[:7], (object(),), *args[8:])  # type: ignore[arg-type]
        with self.assertRaisesRegex(TypeError, "identity must be"):
            AnalysisFinding(
                object(), *args[1:]
            )  # type: ignore[arg-type]

    def test_finding_rejects_duplicate_parent_and_measure_references(self) -> None:
        provenance = FindingProvenance(
            (), (), (), (), TemporalProvenance(), "complete", (), ()
        )
        scope = AnalysisScopeIdentity("instrument", "1", "timeframe", "1")
        with self.assertRaisesRegex(ValueError, "parent_findings.*duplicate"):
            AnalysisFinding(
                self.identity, self.claim, scope, "structure", "swing",
                self.method, (), (self.parent, self.parent), provenance, None,
            )
        repeated_measure = self.measure
        with self.assertRaisesRegex(ValueError, "measure identities must be unique"):
            AnalysisFinding(
                self.identity, self.claim, scope, "structure", "swing",
                self.method, (repeated_measure, repeated_measure), (), provenance, None,
            )

    def test_provenance_rejects_duplicate_exact_source_references(self) -> None:
        observation = SourceObservationIdentity(
            "vision_observation", "vision-31", "r5", "swing.high"
        )
        with self.assertRaisesRegex(ValueError, "source_observations.*duplicate"):
            FindingProvenance(
                (observation, observation), (), (), (), TemporalProvenance(),
                "complete", (), (),
            )


    def test_typed_assertion_preserves_proposition_stance_value_and_evidence(self) -> None:
        from mt5_human.domain.analysis.finding import (
            FindingAssertion,
            NumericRangeAssertionValue,
        )

        evidence = EvidenceIdentity("chart_frame", "frame-17", "r3", "pane-1")
        assertion = FindingAssertion(
            "price.breakout.above_resistance",
            "r2",
            "supports",
            NumericRangeAssertionValue(
                1.1050, 1.1060, "price", "closed", "breakout-range", "v2"
            ),
            (evidence,),
            None,
        )
        self.assertEqual(assertion.proposition_revision, "r2")
        self.assertEqual(assertion.stance, "supports")
        self.assertEqual(assertion.value.lower, 1.1050)
        self.assertEqual(assertion.evidence_references, (evidence,))

    def test_assertion_rejects_non_finite_or_reversed_numeric_range(self) -> None:
        from mt5_human.domain.analysis.finding import NumericRangeAssertionValue

        with self.assertRaisesRegex(ValueError, "must be finite"):
            NumericRangeAssertionValue(
                float("nan"), 2.0, "price", "closed", None, None
            )
        with self.assertRaisesRegex(ValueError, "cannot exceed"):
            NumericRangeAssertionValue(
                2.0, 1.0, "price", "closed", None, None
            )

    def test_assertion_rejects_incomplete_comparator_identity(self) -> None:
        from mt5_human.domain.analysis.finding import NumericAssertionValue

        with self.assertRaisesRegex(ValueError, "identity and version"):
            NumericAssertionValue(1.0, "price", "comparator", None)

    def test_finding_accepts_only_domain_assertion_value(self) -> None:
        from mt5_human.domain.analysis.finding import FindingAssertion

        provenance = FindingProvenance(
            (), (), (), (), TemporalProvenance(), "complete", (), ()
        )
        scope = AnalysisScopeIdentity("instrument", "1", "timeframe", "1")
        assertion = FindingAssertion(
            "proposition", "r1", "unknown", None, (), None
        )
        finding = AnalysisFinding(
            self.identity, self.claim, scope, "structure", "swing",
            self.method, (), (), provenance, None, assertion,
        )
        self.assertEqual(finding.assertion, assertion)
        with self.assertRaisesRegex(TypeError, "FindingAssertion or None"):
            AnalysisFinding(
                self.identity, self.claim, scope, "structure", "swing",
                self.method, (), (), provenance, None, object(),
            )

    def test_finding_identity_is_immutable(self) -> None:
        with self.assertRaises(FrozenInstanceError):
            self.identity.finding_id = "mutated"  # type: ignore[misc]


if __name__ == "__main__":
    unittest.main()
