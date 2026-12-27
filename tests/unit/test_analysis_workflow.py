"""Application-boundary tests for loss-preserving finding DTO translation."""

from __future__ import annotations

import unittest
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from mt5_human.application.analysis_workflow import (
    to_contract_pairwise_dependency_outcome,
    to_domain_analysis_finding,
)
from mt5_human.contracts.analysis import (
    AnalysisFinding as ContractAnalysisFinding,
    AnalysisScopeReference,
    ConfidenceMetadata,
    EvidenceReference,
    FindingProvenance,
    FindingReference,
    MeasureIdentityReference,
    MeasureReference,
    MethodParameter,
    MethodReference,
    ProvenanceFieldStatus,
    SourceObservationReference,
    TargetClaimReference,
)
from mt5_human.contracts.market_data import (
    InputSeriesReference,
    MarketTemporalProvenance,
    SourceRecordReference,
    TemporalIntervalData,
    TimestampProvenance,
)
from mt5_human.domain.analysis.confluence import assess_pairwise_dependency
from mt5_human.domain.market_data.data_freshness import (
    FreshnessPolicy,
    assess_freshness,
)
from mt5_human.domain.market_data.temporal import (
    SourceTimestamp,
    AmbiguousLocalTimeError,
    InconsistentTimezoneProvenanceError,
    NaiveDateTimeError,
)


class AnalysisWorkflowMappingTests(unittest.TestCase):
    def setUp(self) -> None:
        self.event_time = TimestampProvenance(
            datetime(
                2026,
                10,
                25,
                2,
                30,
                tzinfo=ZoneInfo("Europe/Berlin"),
                fold=1,
            ),
            "exchange-clock-v2",
            "Europe/Berlin",
            "2026a",
            3600,
            1,
        )
        self.observation_time = TimestampProvenance(
            datetime(2026, 10, 25, 1, 31, tzinfo=timezone.utc),
            "capture-clock-v1",
            "Etc/UTC",
            "2026a",
            0,
        )
        self.ingestion_time = TimestampProvenance(
            datetime(2026, 10, 25, 1, 32, tzinfo=timezone.utc),
            "application-clock-v1",
            "Etc/UTC",
            "2026a",
            0,
        )
        self.interval = TemporalIntervalData(
            TimestampProvenance(
                datetime(2026, 10, 25, 1, 0, tzinfo=timezone.utc),
                "exchange-clock-v2",
                "Etc/UTC",
                "2026a",
                0,
            ),
            TimestampProvenance(
                datetime(2026, 10, 25, 1, 45, tzinfo=timezone.utc),
                "exchange-clock-v2",
                "Etc/UTC",
                "2026a",
                0,
            ),
        )
        temporal = MarketTemporalProvenance(
            self.event_time,
            self.observation_time,
            self.ingestion_time,
            self.interval,
        )
        provenance = FindingProvenance(
            (
                SourceObservationReference(
                    "vision_observation",
                    "vision-observation-31",
                    "r5",
                    "swing.high",
                ),
            ),
            (
                EvidenceReference(
                    "visual_frame",
                    "frame-31",
                    "r1",
                    "chart-pane-1/candle-17",
                ),
            ),
            (SourceRecordReference("visual-source", "r1", "frame-31", "r1"),),
            (
                InputSeriesReference(
                    "series-eurusd-m1",
                    "r3",
                    "instrument-eurusd",
                    "r2",
                    "timeframe-m1",
                    "r1",
                    "visual-source",
                    "r1",
                    "price",
                ),
            ),
            temporal,
            "complete",
            (ProvenanceFieldStatus("price.high", "present", None),),
            (),
        )
        self.finding = ContractAnalysisFinding(
            FindingReference("finding-swing-high-17", "r2"),
            TargetClaimReference("claim-eurusd-structure", "r1"),
            AnalysisScopeReference(
                "instrument-eurusd",
                "r2",
                "timeframe-m1",
                "r1",
            ),
            "structure",
            "swing_high",
            MethodReference(
                "swing-pivot",
                "2.1",
                "structure",
                (
                    MethodParameter("left_bars", 3, "bars"),
                    MethodParameter("right_bars", 2, "bars"),
                ),
            ),
            (
                MeasureReference(
                    "swing-prominence",
                    "1.2",
                    "domain.analysis.market_structure",
                    "2.1",
                    (MethodParameter("minimum_prominence", 0.0004, "price"),),
                    "price",
                    (MeasureIdentityReference("swing-range", "1.1"),),
                ),
            ),
            (FindingReference("finding-pivot-9", "r4"),),
            provenance,
            ConfidenceMetadata(
                0.73,
                "structure-confidence-v2",
                "swing-quality",
                "2",
                "calibration-structure-2026q2",
                "3",
            ),
        )


    def test_pairwise_dependent_assessment_maps_all_reason_evidence(self) -> None:
        left_contract = replace(
            self.finding,
            identity=FindingReference("finding-left", "r1"),
            parent_findings=(),
        )
        right_contract = replace(
            self.finding,
            identity=FindingReference("finding-right", "r2"),
            parent_findings=(),
        )
        left = to_domain_analysis_finding(left_contract)
        right = to_domain_analysis_finding(right_contract)
        assessment = assess_pairwise_dependency(
            left,
            right,
            findings=(left, right),
            closure_complete=True,
        )
        outcome = to_contract_pairwise_dependency_outcome(
            assessment,
            comparison_id="comparison-1",
            comparison_revision="r1",
            policy_id="lineage-policy",
            policy_version="1",
        )

        self.assertEqual(outcome.disposition, "dependent")
        self.assertEqual(outcome.left_finding.finding_id, "finding-left")
        self.assertEqual(outcome.right_finding.finding_revision, "r2")
        self.assertEqual(outcome.comparison_scope.instrument_revision, "r2")
        self.assertEqual(outcome.target_claim.claim_id, "claim-eurusd-structure")
        self.assertEqual(outcome.policy_version, "1")
        self.assertEqual(outcome.validation_evidence, ())
        self.assertEqual(
            {item.reason_code for item in outcome.reason_evidence},
            set(outcome.reason_codes),
        )
        primary_origin = next(
            item for item in outcome.reason_evidence
            if item.reason_code == "SHARED_PRIMARY_ORIGIN"
        )
        self.assertEqual(
            primary_origin.evidence_references[0].evidence_id,
            "frame-31",
        )
        self.assertTrue(primary_origin.input_field_paths)

    def test_pairwise_unknown_assessment_maps_without_inventing_validation(self) -> None:
        sparse_provenance = replace(
            self.finding.provenance,
            source_observations=(),
            evidence_references=(),
            source_records=(),
            input_series=(),
            temporal=MarketTemporalProvenance(None, None, None, None),
            completeness="unknown",
            field_states=(),
        )
        left_contract = replace(
            self.finding,
            identity=FindingReference("finding-left", "r1"),
            parent_findings=(),
            provenance=sparse_provenance,
            measures=(),
        )
        right_contract = replace(
            self.finding,
            identity=FindingReference("finding-right", "r1"),
            parent_findings=(),
            provenance=sparse_provenance,
            measures=(),
        )
        left = to_domain_analysis_finding(left_contract)
        right = to_domain_analysis_finding(right_contract)
        assessment = assess_pairwise_dependency(
            left,
            right,
            findings=(left, right),
            closure_complete=True,
        )
        outcome = to_contract_pairwise_dependency_outcome(
            assessment,
            comparison_id="comparison-unknown",
            comparison_revision="r1",
            policy_id="lineage-policy",
            policy_version="1",
        )

        self.assertEqual(outcome.disposition, "unknown")
        self.assertEqual(
            outcome.reason_codes,
            (
                "INDEPENDENCE_VALIDATION_INSUFFICIENT",
                "SAME_SCOPE_CONFLICT_UNRESOLVED",
            ),
        )
        conflict_evidence = next(
            item for item in outcome.reason_evidence
            if item.reason_code == "SAME_SCOPE_CONFLICT_UNRESOLVED"
        )
        self.assertTrue(
            any("ASSERTION_MISSING" in path for path in conflict_evidence.input_field_paths)
        )
        self.assertEqual(outcome.validation_evidence, ())

    def test_pairwise_contract_mapping_rejects_missing_policy_identity(self) -> None:
        left = to_domain_analysis_finding(
            replace(self.finding, identity=FindingReference("left", "r1"), parent_findings=())
        )
        right = to_domain_analysis_finding(
            replace(self.finding, identity=FindingReference("right", "r1"), parent_findings=())
        )
        assessment = assess_pairwise_dependency(
            left,
            right,
            findings=(left, right),
            closure_complete=True,
        )
        with self.assertRaisesRegex(ValueError, "policy_version"):
            to_contract_pairwise_dependency_outcome(
                assessment,
                comparison_id="comparison",
                comparison_revision="r1",
                policy_id="policy",
                policy_version=" ",
            )


    def test_stale_freshness_reason_maps_to_pairwise_contract(self) -> None:
        sparse_provenance = replace(
            self.finding.provenance,
            source_observations=(),
            evidence_references=(),
            source_records=(),
            input_series=(),
            temporal=MarketTemporalProvenance(None, None, None, None),
            completeness="unknown",
            field_states=(),
        )
        left_contract = replace(
            self.finding,
            identity=FindingReference("finding-left", "r1"),
            parent_findings=(),
            measures=(),
            provenance=sparse_provenance,
        )
        right_contract = replace(
            self.finding,
            identity=FindingReference("finding-right", "r1"),
            parent_findings=(),
            measures=(),
            provenance=sparse_provenance,
        )
        left = to_domain_analysis_finding(left_contract)
        right = to_domain_analysis_finding(right_contract)
        reference = SourceTimestamp(
            datetime(2026, 12, 27, 12, 0, tzinfo=timezone.utc),
            source_clock_id="reference",
            source_timezone_id="Etc/UTC",
            source_utc_offset_seconds=0,
        )
        observed = SourceTimestamp(
            reference.value - timedelta(seconds=10),
            source_clock_id="source",
            source_timezone_id="Etc/UTC",
            source_utc_offset_seconds=0,
        )
        freshness = assess_freshness(
            observed,
            reference_at=reference,
            policy=FreshnessPolicy(
                "quote-freshness",
                "v1",
                timedelta(seconds=5),
                timedelta(seconds=30),
            ),
        )
        assessment = assess_pairwise_dependency(
            left,
            right,
            findings=(left, right),
            closure_complete=True,
            freshness_assessments=((left.identity, freshness),),
        )
        outcome = to_contract_pairwise_dependency_outcome(
            assessment,
            comparison_id="comparison-stale",
            comparison_revision="r1",
            policy_id="lineage-policy",
            policy_version="1",
        )

        self.assertEqual(outcome.disposition, "unknown")
        self.assertIn("INPUT_STALE", outcome.reason_codes)
        stale_evidence = next(
            item for item in outcome.reason_evidence
            if item.reason_code == "INPUT_STALE"
        )
        self.assertTrue(
            any("policy.policy_version@v1" in path for path in stale_evidence.input_field_paths)
        )


    def test_mapping_preserves_typed_assertion_and_exact_interval(self) -> None:
        from mt5_human.contracts.analysis import (
            FindingAssertion,
            NumericRangeAssertionValue,
        )

        assertion = FindingAssertion(
            "price.breakout.above_resistance",
            "r2",
            "supports",
            NumericRangeAssertionValue(
                1.1050, 1.1060, "price", "closed", "breakout-range", "v2"
            ),
            (EvidenceReference("chart_frame", "frame-17", "r3", "pane-1"),),
            self.interval,
        )
        result = to_domain_analysis_finding(replace(self.finding, assertion=assertion))
        self.assertEqual(result.assertion.proposition_id, "price.breakout.above_resistance")
        self.assertEqual(result.assertion.proposition_revision, "r2")
        self.assertEqual(result.assertion.stance, "supports")
        self.assertEqual(result.assertion.value.lower, 1.1050)
        self.assertEqual(result.assertion.value.comparator_version, "v2")
        self.assertEqual(result.assertion.evidence_references[0].evidence_id, "frame-17")
        self.assertEqual(
            result.assertion.reference_interval.interval.start_utc,
            self.interval.start.value,
        )

    def test_mapping_rejects_untyped_assertion_value(self) -> None:
        from mt5_human.contracts.analysis import FindingAssertion

        assertion = FindingAssertion(
            "proposition", "r1", "supports", {"value": 1.0}, (), None  # type: ignore[arg-type]
        )
        with self.assertRaisesRegex(TypeError, "supported typed Contract value"):
            to_domain_analysis_finding(replace(self.finding, assertion=assertion))

    def test_mapping_preserves_all_finding_identity_and_method_lineage(self) -> None:
        result = to_domain_analysis_finding(self.finding)

        self.assertEqual(result.identity.finding_id, "finding-swing-high-17")
        self.assertEqual(result.identity.finding_revision, "r2")
        self.assertEqual(result.target_claim.claim_revision, "r1")
        self.assertEqual(result.scope.instrument_revision, "r2")
        self.assertEqual(result.scope.timeframe_revision, "r1")
        self.assertEqual(result.method.method_version, "2.1")
        self.assertEqual(result.method.parameters[0].value, 3)
        self.assertEqual(result.measures[0].owner_version, "2.1")
        self.assertEqual(
            result.measures[0].upstream_measures[0].measure_version,
            "1.1",
        )
        self.assertEqual(result.parent_findings[0].finding_revision, "r4")

    def test_mapping_preserves_source_evidence_and_series_revisions(self) -> None:
        result = to_domain_analysis_finding(self.finding)
        provenance = result.provenance

        self.assertEqual(
            provenance.source_observations[0].observation_revision,
            "r5",
        )
        self.assertEqual(
            provenance.evidence_references[0].field_reference,
            "chart-pane-1/candle-17",
        )
        self.assertEqual(provenance.source_records[0].record_revision, "r1")
        self.assertEqual(provenance.input_series[0].series_revision, "r3")
        self.assertEqual(provenance.field_states[0].state, "present")
        self.assertEqual(provenance.completeness, "complete")

    def test_mapping_preserves_each_temporal_role_interval_and_fold(self) -> None:
        result = to_domain_analysis_finding(self.finding)
        temporal = result.provenance.temporal
        assert temporal.event_time is not None
        assert temporal.observation_time is not None
        assert temporal.ingestion_time is not None
        assert temporal.reference_interval is not None

        self.assertEqual(temporal.event_time.source_clock_id, "exchange-clock-v2")
        self.assertEqual(temporal.event_time.ambiguous_fold, 1)
        self.assertEqual(temporal.event_time.value.fold, 1)
        self.assertEqual(
            temporal.observation_time.source_clock_id,
            "capture-clock-v1",
        )
        self.assertEqual(
            temporal.ingestion_time.source_clock_id,
            "application-clock-v1",
        )
        self.assertEqual(
            temporal.reference_interval.start.source_clock_id,
            "exchange-clock-v2",
        )
        self.assertLess(
            temporal.reference_interval.interval.start_utc,
            temporal.reference_interval.interval.end_utc,
        )

    def test_mapping_preserves_specialist_confidence_without_rescaling(self) -> None:
        result = to_domain_analysis_finding(self.finding)

        assert result.confidence is not None
        self.assertEqual(result.confidence.value, 0.73)
        self.assertEqual(result.confidence.scale_id, "structure-confidence-v2")
        self.assertEqual(result.confidence.calibration_version, "3")

    def test_scope_mismatch_fails_closed_in_domain_constructor(self) -> None:
        series = replace(
            self.finding.provenance.input_series[0],
            instrument_revision="r99",
        )
        provenance = replace(
            self.finding.provenance,
            input_series=(series,),
        )
        finding = replace(self.finding, provenance=provenance)

        with self.assertRaisesRegex(ValueError, "must match"):
            to_domain_analysis_finding(finding)

    def test_unsupported_interval_boundary_is_rejected(self) -> None:
        interval = replace(
            self.interval,
            boundary="end_inclusive",  # type: ignore[arg-type]
        )
        temporal = replace(
            self.finding.provenance.temporal,
            reference_interval=interval,
        )
        provenance = replace(self.finding.provenance, temporal=temporal)
        finding = replace(self.finding, provenance=provenance)

        with self.assertRaisesRegex(ValueError, "start-inclusive/end-exclusive"):
            to_domain_analysis_finding(finding)

    def test_ambiguous_local_time_without_fold_is_rejected(self) -> None:
        event = replace(self.event_time, ambiguous_fold=None)
        temporal = replace(self.finding.provenance.temporal, event_time=event)
        provenance = replace(self.finding.provenance, temporal=temporal)
        finding = replace(self.finding, provenance=provenance)

        with self.assertRaises(AmbiguousLocalTimeError):
            to_domain_analysis_finding(finding)

    def test_naive_timestamp_is_rejected(self) -> None:
        event = replace(
            self.event_time,
            value=datetime(2026, 10, 25, 2, 30),
            source_timezone_id=None,
            source_utc_offset_seconds=None,
            ambiguous_fold=None,
        )
        temporal = replace(self.finding.provenance.temporal, event_time=event)
        provenance = replace(self.finding.provenance, temporal=temporal)
        finding = replace(self.finding, provenance=provenance)

        with self.assertRaises(NaiveDateTimeError):
            to_domain_analysis_finding(finding)

    def test_timezone_identity_mismatch_is_rejected(self) -> None:
        event = replace(self.event_time, source_timezone_id="Europe/Paris")
        temporal = replace(self.finding.provenance.temporal, event_time=event)
        provenance = replace(self.finding.provenance, temporal=temporal)
        finding = replace(self.finding, provenance=provenance)

        with self.assertRaises(InconsistentTimezoneProvenanceError):
            to_domain_analysis_finding(finding)

    def test_non_finite_specialist_confidence_is_rejected(self) -> None:
        assert self.finding.confidence is not None
        confidence = replace(self.finding.confidence, value=float("nan"))
        finding = replace(self.finding, confidence=confidence)

        with self.assertRaisesRegex(ValueError, "finite"):
            to_domain_analysis_finding(finding)

    def test_missing_temporal_container_is_rejected(self) -> None:
        provenance = replace(self.finding.provenance, temporal=None)
        finding = replace(self.finding, provenance=provenance)

        with self.assertRaisesRegex(TypeError, "MarketTemporalProvenance"):
            to_domain_analysis_finding(finding)

    def test_invalid_contract_literal_is_rejected_at_application_boundary(self) -> None:
        field_state = replace(
            self.finding.provenance.field_states[0],
            state="invented",  # type: ignore[arg-type]
        )
        provenance = replace(
            self.finding.provenance,
            field_states=(field_state,),
        )
        finding = replace(self.finding, provenance=provenance)

        with self.assertRaisesRegex(ValueError, "provenance field state"):
            to_domain_analysis_finding(finding)


if __name__ == "__main__":
    unittest.main()
