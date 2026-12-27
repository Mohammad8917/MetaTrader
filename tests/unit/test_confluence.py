"""Executable tests for deterministic Domain lineage-graph validation."""

from __future__ import annotations

import unittest

from mt5_human.domain.analysis.confluence import validate_lineage_graph
from mt5_human.domain.analysis.finding import (
    AnalysisFinding,
    AnalysisScopeIdentity,
    FindingIdentity,
    FindingProvenance,
    MeasureIdentity,
    MeasureReference,
    MethodIdentity,
    TargetClaimIdentity,
)
from mt5_human.domain.market_data.temporal import TemporalProvenance


class LineageGraphValidationTests(unittest.TestCase):
    def finding(
        self,
        finding_id: str,
        revision: str = "r1",
        *,
        parents: tuple[FindingIdentity, ...] = (),
        measures: tuple[MeasureReference, ...] = (),
    ) -> AnalysisFinding:
        return AnalysisFinding(
            FindingIdentity(finding_id, revision),
            TargetClaimIdentity("claim", "r1"),
            AnalysisScopeIdentity("instrument", "r1", "timeframe", "r1"),
            "structure",
            "swing",
            MethodIdentity("method", "1", "structure", ()),
            measures,
            parents,
            FindingProvenance((), (), (), (), TemporalProvenance(), "complete", (), ()),
            None,
        )

    def measure(
        self,
        measure_id: str,
        version: str = "1",
        upstream: tuple[MeasureIdentity, ...] = (),
        *,
        owner: str = "owner",
    ) -> MeasureReference:
        return MeasureReference(
            measure_id, version, owner, "1", (), "price", upstream
        )

    def codes(
        self, findings: tuple[AnalysisFinding, ...], *, closure_complete: bool = True
    ) -> set[str]:
        return {
            issue.code
            for issue in validate_lineage_graph(
                findings, closure_complete=closure_complete
            )
        }

    def test_closed_acyclic_finding_and_measure_graph_is_clean(self) -> None:
        base_measure = self.measure("base")
        derived_measure = self.measure(
            "derived", upstream=(MeasureIdentity("base", "1"),)
        )
        parent = self.finding("parent", measures=(base_measure,))
        child = self.finding(
            "child",
            parents=(parent.identity,),
            measures=(derived_measure,),
        )
        self.assertEqual(
            validate_lineage_graph((parent, child), closure_complete=True), ()
        )

    def test_missing_parent_is_reported_as_dangling(self) -> None:
        child = self.finding(
            "child", parents=(FindingIdentity("missing", "r1"),)
        )
        self.assertIn("DANGLING_PARENT_FINDING", self.codes((child,)))

    def test_parent_revision_mismatch_is_not_resolved_by_id_alone(self) -> None:
        parent = self.finding("parent", "r2")
        child = self.finding(
            "child", parents=(FindingIdentity("parent", "r1"),)
        )
        self.assertIn(
            "FINDING_REVISION_MISMATCH", self.codes((parent, child))
        )

    def test_duplicate_finding_identity_is_reported(self) -> None:
        item = self.finding("same")
        self.assertIn(
            "DUPLICATE_FINDING_IDENTITY", self.codes((item, item))
        )

    def test_finding_cycle_is_reported(self) -> None:
        left = self.finding("left", parents=(FindingIdentity("right", "r1"),))
        right = self.finding("right", parents=(FindingIdentity("left", "r1"),))
        self.assertIn(
            "FINDING_LINEAGE_CYCLE", self.codes((left, right))
        )

    def test_missing_upstream_measure_is_reported(self) -> None:
        derived = self.measure(
            "derived", upstream=(MeasureIdentity("missing", "1"),)
        )
        finding = self.finding("finding", measures=(derived,))
        self.assertIn(
            "DANGLING_UPSTREAM_MEASURE", self.codes((finding,))
        )

    def test_upstream_measure_revision_mismatch_is_reported(self) -> None:
        base = self.measure("base", "r2")
        derived = self.measure(
            "derived", upstream=(MeasureIdentity("base", "r1"),)
        )
        finding = self.finding("finding", measures=(base, derived))
        self.assertIn(
            "MEASURE_REVISION_MISMATCH", self.codes((finding,))
        )

    def test_conflicting_measure_definitions_are_reported(self) -> None:
        first = self.measure("shared", owner="owner-a")
        second = self.measure("shared", owner="owner-b")
        findings = (
            self.finding("first", measures=(first,)),
            self.finding("second", measures=(second,)),
        )
        self.assertIn(
            "CONFLICTING_MEASURE_DEFINITION", self.codes(findings)
        )

    def test_identical_shared_measure_definition_is_allowed(self) -> None:
        shared = self.measure("shared")
        findings = (
            self.finding("first", measures=(shared,)),
            self.finding("second", measures=(shared,)),
        )
        self.assertEqual(validate_lineage_graph(findings, closure_complete=True), ())

    def test_measure_cycle_is_reported(self) -> None:
        first = self.measure(
            "first", upstream=(MeasureIdentity("second", "1"),)
        )
        second = self.measure(
            "second", upstream=(MeasureIdentity("first", "1"),)
        )
        finding = self.finding("finding", measures=(first, second))
        self.assertIn("MEASURE_LINEAGE_CYCLE", self.codes((finding,)))

    def test_incomplete_snapshot_never_claims_missing_parent_is_dangling(self) -> None:
        child = self.finding(
            "child", parents=(FindingIdentity("not-loaded", "r1"),)
        )
        codes = self.codes((child,), closure_complete=False)
        self.assertIn("INCOMPLETE_GRAPH_SNAPSHOT", codes)
        self.assertIn("UNRESOLVED_PARENT_FINDING", codes)
        self.assertNotIn("DANGLING_PARENT_FINDING", codes)

    def test_incomplete_snapshot_marks_missing_measure_unresolved(self) -> None:
        derived = self.measure(
            "derived", upstream=(MeasureIdentity("not-loaded", "1"),)
        )
        finding = self.finding("finding", measures=(derived,))
        codes = self.codes((finding,), closure_complete=False)
        self.assertIn("UNRESOLVED_UPSTREAM_MEASURE", codes)
        self.assertNotIn("DANGLING_UPSTREAM_MEASURE", codes)

    def test_closure_flag_must_be_boolean(self) -> None:
        with self.assertRaisesRegex(TypeError, "must be a bool"):
            validate_lineage_graph((), closure_complete=1)  # type: ignore[arg-type]

    def test_graph_requires_an_immutable_tuple(self) -> None:
        with self.assertRaisesRegex(TypeError, "must be a tuple"):
            validate_lineage_graph([], closure_complete=True)  # type: ignore[arg-type]

    def test_graph_rejects_non_finding_nodes(self) -> None:
        invalid_nodes = (object(),)
        with self.assertRaisesRegex(TypeError, "AnalysisFinding"):
            validate_lineage_graph(
                invalid_nodes, closure_complete=True
            )  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
