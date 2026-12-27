"""Executable tests for pairwise confluence and lineage graph validation."""

from __future__ import annotations

import unittest
from datetime import datetime, timedelta, timezone

from mt5_human.domain.analysis.confluence import (
    assess_pairwise_dependency,
    validate_lineage_graph,
)
from mt5_human.domain.analysis.finding import (
    AnalysisFinding,
    AnalysisScopeIdentity,
    EvidenceIdentity,
    FindingIdentity,
    FindingProvenance,
    MeasureIdentity,
    MeasureReference,
    MethodIdentity,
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


class ConfluenceAssessmentTests(unittest.TestCase):
    def provenance(
        self,
        *,
        observations: tuple[SourceObservationIdentity, ...] = (),
        evidence: tuple[EvidenceIdentity, ...] = (),
        records: tuple[SourceRecordIdentity, ...] = (),
        series: tuple[PriceSeriesIdentity, ...] = (),
        start: datetime | None = None,
        end: datetime | None = None,
        completeness: str = "complete",
    ) -> FindingProvenance:
        interval = None
        if start is not None and end is not None:
            interval = TemporalIntervalProvenance(
                SourceTimestamp(start),
                SourceTimestamp(end),
            )
        return FindingProvenance(
            observations,
            evidence,
            records,
            series,
            TemporalProvenance(reference_interval=interval),
            completeness,  # type: ignore[arg-type]
            (),
            (),
        )

    def finding(
        self,
        finding_id: str,
        *,
        parents: tuple[FindingIdentity, ...] = (),
        measures: tuple[MeasureReference, ...] = (),
        provenance: FindingProvenance | None = None,
        target: TargetClaimIdentity | None = None,
        scope: AnalysisScopeIdentity | None = None,
    ) -> AnalysisFinding:
        return AnalysisFinding(
            FindingIdentity(finding_id, "r1"),
            target or TargetClaimIdentity("claim", "r1"),
            scope or AnalysisScopeIdentity("instrument", "r1", "timeframe", "r1"),
            "structure",
            "swing",
            MethodIdentity("method", "1", "structure", ()),
            measures,
            parents,
            provenance or self.provenance(),
            None,
        )

    def measure(
        self,
        measure_id: str,
        *,
        upstream: tuple[MeasureIdentity, ...] = (),
    ) -> MeasureReference:
        return MeasureReference(measure_id, "1", "owner", "1", (), "price", upstream)

    def assess(
        self,
        left: AnalysisFinding,
        right: AnalysisFinding,
        findings: tuple[AnalysisFinding, ...] | None = None,
        *,
        closure_complete: bool = True,
    ):
        return assess_pairwise_dependency(
            left,
            right,
            findings=findings or (left, right),
            closure_complete=closure_complete,
        )

    def test_shared_observation_is_dependent_even_when_field_references_differ(self) -> None:
        left = self.finding(
            "left",
            provenance=self.provenance(observations=(
                SourceObservationIdentity("vision_observation", "frame-1", "v1", "price.high"),
            )),
        )
        right = self.finding(
            "right",
            provenance=self.provenance(observations=(
                SourceObservationIdentity("vision_observation", "frame-1", "v1", "price.low"),
            )),
        )
        result = self.assess(left, right)
        self.assertEqual(result.disposition, "dependent")
        self.assertIn("SHARED_PRIMARY_ORIGIN", result.reason_codes)

    def test_shared_evidence_artifact_is_dependent_across_field_references(self) -> None:
        left = self.finding(
            "left",
            provenance=self.provenance(evidence=(
                EvidenceIdentity("screenshot", "artifact", "rev-1", "region.a"),
            )),
        )
        right = self.finding(
            "right",
            provenance=self.provenance(evidence=(
                EvidenceIdentity("screenshot", "artifact", "rev-1", "region.b"),
            )),
        )
        result = self.assess(left, right)
        self.assertEqual(result.disposition, "dependent")
        self.assertIn("SHARED_PRIMARY_ORIGIN", result.reason_codes)

    def test_shared_source_record_is_dependent(self) -> None:
        record = SourceRecordIdentity("feed", "f1", "record", "r7")
        left = self.finding("left", provenance=self.provenance(records=(record,)))
        right = self.finding("right", provenance=self.provenance(records=(record,)))
        result = self.assess(left, right)
        self.assertEqual(result.disposition, "dependent")
        self.assertIn("OVERLAPPING_SOURCE_RECORDS", result.reason_codes)

    def test_shared_parent_is_dependent(self) -> None:
        parent = self.finding("parent")
        left = self.finding("left", parents=(parent.identity,))
        right = self.finding("right", parents=(parent.identity,))
        result = self.assess(left, right, (parent, left, right))
        self.assertEqual(result.disposition, "dependent")
        self.assertIn("SHARED_DERIVATION", result.reason_codes)

    def test_ancestor_relationship_is_dependent_and_non_transitive(self) -> None:
        root = self.finding("root")
        middle = self.finding("middle", parents=(root.identity,))
        leaf = self.finding("leaf", parents=(middle.identity,))
        result = self.assess(root, leaf, (root, middle, leaf))
        self.assertEqual(result.disposition, "dependent")
        self.assertIn("SHARED_DERIVATION", result.reason_codes)

    def test_shared_upstream_measure_is_dependent(self) -> None:
        base = self.measure("base")
        left_measure = self.measure("left-derived", upstream=(MeasureIdentity("base", "1"),))
        right_measure = self.measure("right-derived", upstream=(MeasureIdentity("base", "1"),))
        left = self.finding("left", measures=(left_measure, base))
        right = self.finding("right", measures=(right_measure,))
        result = self.assess(left, right)
        self.assertEqual(result.disposition, "dependent")
        self.assertIn("SHARED_DERIVATION", result.reason_codes)

    def test_same_series_overlapping_half_open_intervals_are_dependent(self) -> None:
        series = PriceSeriesIdentity(
            "series", "v1", "instrument", "r1", "timeframe", "r1", "feed", "f1", "price"
        )
        start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        left = self.finding(
            "left",
            provenance=self.provenance(series=(series,), start=start, end=start + timedelta(minutes=10)),
        )
        right = self.finding(
            "right",
            provenance=self.provenance(series=(series,), start=start + timedelta(minutes=5), end=start + timedelta(minutes=15)),
        )
        result = self.assess(left, right)
        self.assertEqual(result.disposition, "dependent")
        self.assertIn("OVERLAPPING_SERIES_INTERVAL", result.reason_codes)

    def test_adjacent_same_series_intervals_are_not_overlap_or_independence(self) -> None:
        series = PriceSeriesIdentity(
            "series", "v1", "instrument", "r1", "timeframe", "r1", "feed", "f1", "price"
        )
        start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        left = self.finding(
            "left",
            provenance=self.provenance(series=(series,), start=start, end=start + timedelta(minutes=10)),
        )
        right = self.finding(
            "right",
            provenance=self.provenance(series=(series,), start=start + timedelta(minutes=10), end=start + timedelta(minutes=20)),
        )
        result = self.assess(left, right)
        self.assertEqual(result.disposition, "unknown")
        self.assertNotIn("OVERLAPPING_SERIES_INTERVAL", result.reason_codes)
        self.assertIn("INDEPENDENCE_VALIDATION_INSUFFICIENT", result.reason_codes)

    def test_same_time_on_different_series_is_not_shared_input_evidence(self) -> None:
        start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        common = dict(start=start, end=start + timedelta(minutes=10))
        series_a = PriceSeriesIdentity(
            "series-a", "v1", "instrument", "r1", "timeframe", "r1", "feed", "f1", "price"
        )
        series_b = PriceSeriesIdentity(
            "series-b", "v1", "instrument", "r1", "timeframe", "r1", "feed", "f1", "price"
        )
        left = self.finding("left", provenance=self.provenance(series=(series_a,), **common))
        right = self.finding("right", provenance=self.provenance(series=(series_b,), **common))
        result = self.assess(left, right)
        self.assertEqual(result.disposition, "unknown")
        self.assertNotIn("OVERLAPPING_SERIES_INTERVAL", result.reason_codes)

    def test_incomplete_graph_never_grants_independent_disposition(self) -> None:
        parent_ref = FindingIdentity("not-loaded", "r1")
        left = self.finding("left", parents=(parent_ref,))
        right = self.finding("right")
        result = self.assess(left, right, (left, right), closure_complete=False)
        self.assertEqual(result.disposition, "unknown")
        self.assertIn("LINEAGE_INCOMPLETE_PARENT", result.reason_codes)
        self.assertIn("INDEPENDENCE_VALIDATION_INSUFFICIENT", result.reason_codes)

    def test_scope_mismatch_excludes_pair_before_assessment(self) -> None:
        left = self.finding("left")
        right = self.finding(
            "right",
            scope=AnalysisScopeIdentity("instrument", "r2", "timeframe", "r1"),
        )
        self.assertIsNone(self.assess(left, right))

    def test_pair_order_is_canonical_and_symmetric(self) -> None:
        observation = SourceObservationIdentity("vision_observation", "frame", "r1", None)
        left = self.finding("z-left", provenance=self.provenance(observations=(observation,)))
        right = self.finding("a-right", provenance=self.provenance(observations=(observation,)))
        forward = self.assess(left, right)
        reverse = self.assess(right, left)
        self.assertEqual(forward, reverse)

    def test_dependent_relation_is_not_inferred_transitively(self) -> None:
        common_ab = self.finding("common-ab")
        common_bc = self.finding("common-bc")
        a = self.finding("a", parents=(common_ab.identity,))
        b = self.finding("b", parents=(common_ab.identity, common_bc.identity))
        c = self.finding("c", parents=(common_bc.identity,))
        graph = (common_ab, common_bc, a, b, c)
        self.assertEqual(self.assess(a, b, graph).disposition, "dependent")
        self.assertEqual(self.assess(b, c, graph).disposition, "dependent")
        ac = self.assess(a, c, graph)
        self.assertEqual(ac.disposition, "unknown")
        self.assertNotIn("SHARED_DERIVATION", ac.reason_codes)


    def test_same_unresolved_parent_reference_is_not_positive_dependency(self) -> None:
        unresolved = FindingIdentity("missing-parent", "r1")
        left = self.finding("left", parents=(unresolved,))
        right = self.finding("right", parents=(unresolved,))
        result = self.assess(left, right, (left, right))
        self.assertEqual(result.disposition, "unknown")
        self.assertNotIn("SHARED_DERIVATION", result.reason_codes)
        self.assertIn("LINEAGE_CYCLE_OR_DANGLING_REFERENCE", result.reason_codes)

    def test_conflicting_shared_measure_definition_is_not_positive_dependency(self) -> None:
        first = MeasureReference("shared", "1", "owner-a", "1", (), "price", ())
        second = MeasureReference("shared", "1", "owner-b", "1", (), "price", ())
        left = self.finding("left", measures=(first,))
        right = self.finding("right", measures=(second,))
        result = self.assess(left, right)
        self.assertEqual(result.disposition, "unknown")
        self.assertNotIn("SHARED_DERIVATION", result.reason_codes)
        self.assertIn("LINEAGE_PROVENANCE_INCONSISTENT", result.reason_codes)

    def test_unrelated_broken_graph_node_does_not_poison_pair_assessment(self) -> None:
        left = self.finding("left")
        right = self.finding("right")
        unrelated = self.finding(
            "unrelated",
            parents=(FindingIdentity("missing", "r1"),),
        )
        result = self.assess(left, right, (left, right, unrelated))
        self.assertEqual(result.disposition, "unknown")
        self.assertNotIn("LINEAGE_CYCLE_OR_DANGLING_REFERENCE", result.reason_codes)

    def test_lineage_graph_validation_still_reports_dangling_parent(self) -> None:
        child = self.finding("child", parents=(FindingIdentity("missing", "r1"),))
        issues = validate_lineage_graph((child,), closure_complete=True)
        self.assertIn("DANGLING_PARENT_FINDING", {issue.code for issue in issues})


if __name__ == "__main__":
    unittest.main()
