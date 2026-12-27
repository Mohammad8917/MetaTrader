"""Contract-shape tests for analysis findings and lineage references."""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone

from mt5_human.contracts.analysis import (
    AnalysisFinding,
    AnalysisScopeReference,
    ConfidenceMetadata,
    DependencyReasonEvidence,
    EvidenceReference,
    FindingProvenance,
    FindingReference,
    MeasureIdentityReference,
    MeasureReference,
    MethodParameter,
    MethodReference,
    PairwiseDependencyOutcome,
    SourceObservationReference,
    TargetClaimReference,
)
from mt5_human.contracts.market_data import (
    InputSeriesReference,
    MarketTemporalProvenance,
    SourceRecordReference,
    TimestampProvenance,
)


class AnalysisContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.finding_ref = FindingReference("finding-swing-high-17", "r2")
        self.parent_ref = FindingReference("finding-pivot-9", "r4")
        self.claim_ref = TargetClaimReference("claim-eurusd-structure", "r1")
        self.scope_ref = AnalysisScopeReference(
            "instrument-eurusd", "r2", "timeframe-m1", "r1"
        )
        self.observation_ref = SourceObservationReference(
            "vision_observation", "vision-observation-31", "r5", "swing.high"
        )
        self.evidence_ref = EvidenceReference(
            "visual_frame", "frame-31", "r1", "chart-pane-1/candle-17"
        )
        self.record_ref = SourceRecordReference("visual-source", "r1", "frame-31", "r1")
        self.series_ref = InputSeriesReference(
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
        self.temporal = MarketTemporalProvenance(
            TimestampProvenance(
                datetime(2026, 6, 1, 10, 0, tzinfo=timezone.utc),
                "exchange-clock-v2", "Etc/UTC", "2026a", 0,
            ),
            TimestampProvenance(
                datetime(2026, 6, 1, 10, 0, 1, tzinfo=timezone.utc),
                "capture-clock-v1", "Etc/UTC", "2026a", 0,
            ),
            TimestampProvenance(
                datetime(2026, 6, 1, 10, 0, 2, tzinfo=timezone.utc),
                "application-clock-v1", "Etc/UTC", "2026a", 0,
            ),
            None,
        )
        self.method = MethodReference(
            "swing-pivot", "2.1", "structure",
            (
                MethodParameter("left_bars", 3, "bars"),
                MethodParameter("right_bars", 2, "bars"),
            ),
        )
        self.measure = MeasureReference(
            "swing-prominence", "1.2", "domain.analysis.market_structure",
            "2.1", (MethodParameter("minimum_prominence", 0.0004, "price"),),
            "price", (MeasureIdentityReference("swing-range", "1.1"),)
        )

    def test_finding_preserves_claim_method_measure_and_parent_revisions(self) -> None:
        provenance = FindingProvenance(
            (self.observation_ref,),
            (self.evidence_ref,),
            (self.record_ref,),
            (self.series_ref,),
            self.temporal,
            "complete",
            (),
            (),
        )
        finding = AnalysisFinding(
            self.finding_ref,
            self.claim_ref,
            AnalysisScopeReference(
                "instrument-eurusd", "r2", "timeframe-m1", "r1"
            ),
            "structure",
            "swing_high",
            self.method,
            (self.measure,),
            (self.parent_ref,),
            provenance,
            None,
        )
        self.assertEqual(finding.identity.finding_revision, "r2")
        self.assertEqual(finding.target_claim.claim_revision, "r1")
        self.assertEqual(finding.scope.instrument_revision, "r2")
        self.assertEqual(finding.scope.timeframe_revision, "r1")
        self.assertEqual(finding.method.parameters[0].value, 3)
        self.assertEqual(finding.measures[0].owner_version, "2.1")
        self.assertEqual(finding.parent_findings, (self.parent_ref,))
        self.assertEqual(
            finding.provenance.temporal.event_time.source_clock_id,
            "exchange-clock-v2",
        )
        self.assertEqual(
            finding.provenance.temporal.observation_time.source_clock_id,
            "capture-clock-v1",
        )
        self.assertEqual(
            finding.provenance.temporal.ingestion_time.source_clock_id,
            "application-clock-v1",
        )

    def test_visual_evidence_retains_exact_field_reference(self) -> None:
        self.assertEqual(self.evidence_ref.evidence_revision, "r1")
        self.assertEqual(self.evidence_ref.field_reference, "chart-pane-1/candle-17")
        self.assertEqual(self.observation_ref.field_reference, "swing.high")

    def test_incomplete_provenance_is_explicit_and_not_filled(self) -> None:
        provenance = FindingProvenance(
            (),
            (),
            (),
            (),
            MarketTemporalProvenance(None, None, None, None),
            "unknown",
            (),
            ("LINEAGE_MISSING_SOURCE",)
        )
        self.assertEqual(provenance.completeness, "unknown")
        self.assertEqual(provenance.missing_reason_codes, ("LINEAGE_MISSING_SOURCE",))

    def test_confidence_keeps_specialist_scale_and_calibration_identity(self) -> None:
        confidence = ConfidenceMetadata(
            0.73, "structure-confidence-v2", "swing-quality", "2",
            "calibration-structure-2026q2", "3"
        )
        self.assertEqual(confidence.value, 0.73)
        self.assertEqual(confidence.scale_id, "structure-confidence-v2")
        self.assertEqual(confidence.semantics_id, "swing-quality")
        self.assertEqual(confidence.calibration_version, "3")

    def test_pairwise_unknown_outcome_and_policy_provenance_are_representable(
        self,
    ) -> None:
        outcome = PairwiseDependencyOutcome(
            "comparison-1",
            "r1",
            self.finding_ref,
            self.parent_ref,
            self.scope_ref,
            self.claim_ref,
            "ana03-pairwise-lineage",
            "1",
            "unknown",
            ("INDEPENDENCE_VALIDATION_INSUFFICIENT",),
            (self.evidence_ref,),
            (
                DependencyReasonEvidence(
                    "INDEPENDENCE_VALIDATION_INSUFFICIENT",
                    (),
                    ("method_pair_validation",),
                ),
            ),
        )
        self.assertEqual(outcome.disposition, "unknown")
        self.assertEqual(outcome.comparison_scope, self.scope_ref)
        self.assertEqual(outcome.policy_version, "1")
        self.assertEqual(outcome.validation_evidence, (self.evidence_ref,))

    def test_pairwise_outcome_retains_both_immutable_finding_revisions(self) -> None:
        outcome = PairwiseDependencyOutcome(
            "comparison-2", "r1", self.finding_ref, self.parent_ref,
            self.scope_ref, self.claim_ref, "policy-1", "1", "dependent",
            ("SHARED_PRIMARY_ORIGIN",),
            (),
            (
                DependencyReasonEvidence(
                    "SHARED_PRIMARY_ORIGIN",
                    (self.evidence_ref,),
                    (),
                ),
            ),
        )
        self.assertEqual(outcome.left_finding.finding_revision, "r2")
        self.assertEqual(outcome.right_finding.finding_revision, "r4")

    def test_pairwise_reason_evidence_preserves_supporting_references(self) -> None:
        evidence = DependencyReasonEvidence(
            "SHARED_PRIMARY_ORIGIN", (self.evidence_ref,), ()
        )
        self.assertEqual(evidence.evidence_references, (self.evidence_ref,))

    def test_pairwise_reason_evidence_must_cover_all_reason_codes(self) -> None:
        with self.assertRaisesRegex(ValueError, "cover every"):
            PairwiseDependencyOutcome(
                "comparison-4", "r1", self.finding_ref, self.parent_ref,
                self.scope_ref, self.claim_ref, "policy-1", "1", "unknown",
                ("SHARED_PRIMARY_ORIGIN", "INDEPENDENCE_VALIDATION_INSUFFICIENT"),
                (),
                (
                    DependencyReasonEvidence(
                        "SHARED_PRIMARY_ORIGIN", (self.evidence_ref,), ()
                    ),
                ),
            )

    def test_reason_evidence_requires_supporting_reference_or_input_path(
        self,
    ) -> None:
        with self.assertRaisesRegex(ValueError, "identify evidence or an input field"):
            DependencyReasonEvidence("SHARED_PRIMARY_ORIGIN", (), ())

    def test_independent_disposition_requires_validation_evidence(self) -> None:
        with self.assertRaisesRegex(ValueError, "requires validation evidence"):
            PairwiseDependencyOutcome(
                "comparison-independent-1", "r1", self.finding_ref,
                self.parent_ref, self.scope_ref, self.claim_ref,
                "policy-1", "1", "independent", ("INDEPENDENCE_VALIDATED",),
                (),
                (
                    DependencyReasonEvidence(
                        "INDEPENDENCE_VALIDATED", (), ("method_pair_validation",)
                    ),
                ),
            )

    def test_independent_disposition_cannot_include_shared_origin_reason(self) -> None:
        with self.assertRaisesRegex(ValueError, "cannot be marked independent"):
            PairwiseDependencyOutcome(
                "comparison-independent-2", "r1", self.finding_ref,
                self.parent_ref, self.scope_ref, self.claim_ref,
                "policy-1", "1", "independent",
                ("INDEPENDENCE_VALIDATED", "SHARED_PRIMARY_ORIGIN"),
                (self.evidence_ref,),
                (
                    DependencyReasonEvidence(
                        "INDEPENDENCE_VALIDATED", (self.evidence_ref,), ()
                    ),
                    DependencyReasonEvidence(
                        "SHARED_PRIMARY_ORIGIN", (self.evidence_ref,), ()
                    ),
                ),
            )

    def test_measure_retains_versioned_upstream_measure_references(self) -> None:
        self.assertEqual(
            self.measure.upstream_measures,
            (MeasureIdentityReference("swing-range", "1.1"),),
        )

    def test_pairwise_comparison_keeps_exact_target_claim_revision(self) -> None:
        outcome = PairwiseDependencyOutcome(
            "comparison-3", "r1", self.finding_ref, self.parent_ref,
            self.scope_ref, self.claim_ref, "policy-1", "1", "unknown",
            ("INDEPENDENCE_VALIDATION_INSUFFICIENT",),
            (),
            (
                DependencyReasonEvidence(
                    "INDEPENDENCE_VALIDATION_INSUFFICIENT",
                    (),
                    ("method_pair_validation",),
                ),
            ),
        )
        self.assertEqual(outcome.target_claim, self.claim_ref)

    def test_mutable_parameter_container_is_rejected(self) -> None:
        with self.assertRaises(TypeError):
            MethodReference("method", "1", "family", [])  # type: ignore[arg-type]

    def test_contract_values_are_frozen(self) -> None:
        with self.assertRaises(FrozenInstanceError):
            self.finding_ref.finding_id = "mutated"  # type: ignore[misc]


if __name__ == "__main__":
    unittest.main()
