"""Executable tests for conservative same-scope assertion conflict policy."""

from __future__ import annotations

import unittest
from dataclasses import replace
from datetime import datetime, timedelta, timezone

from mt5_human.domain.analysis.analysis_conflicts import assess_same_scope_conflict
from mt5_human.domain.analysis.finding import (
    AnalysisFinding,
    AnalysisScopeIdentity,
    CategoricalAssertionValue,
    EvidenceIdentity,
    FindingAssertion,
    FindingIdentity,
    FindingProvenance,
    MethodIdentity,
    MethodParameter,
    TargetClaimIdentity,
)
from mt5_human.domain.market_data.data_freshness import FreshnessPolicy, assess_freshness
from mt5_human.domain.market_data.temporal import (
    SourceTimestamp,
    TemporalIntervalProvenance,
    TemporalProvenance,
)


class SameScopeConflictTests(unittest.TestCase):
    def setUp(self) -> None:
        self.claim = TargetClaimIdentity("claim-price-breakout", "r2")
        self.scope = AnalysisScopeIdentity("instrument-x", "r3", "timeframe-m5", "r1")
        self.method = MethodIdentity("breakout-detector", "v2", "structure", ())
        self.start = SourceTimestamp(
            datetime(2026, 12, 27, 10, 0, tzinfo=timezone.utc),
            "exchange", "Etc/UTC", None, 0,
        )
        self.end = SourceTimestamp(
            datetime(2026, 12, 27, 10, 5, tzinfo=timezone.utc),
            "exchange", "Etc/UTC", None, 0,
        )
        self.interval = TemporalIntervalProvenance(self.start, self.end)
        self.evidence_left = EvidenceIdentity("chart_frame", "frame-left", "r1", "pane-1")
        self.evidence_right = EvidenceIdentity("chart_frame", "frame-right", "r1", "pane-1")
        self.reference = SourceTimestamp(
            datetime(2026, 12, 27, 10, 5, tzinfo=timezone.utc),
            "reference", "Etc/UTC", None, 0,
        )
        self.policy = FreshnessPolicy(
            "assertion-freshness",
            "v1",
            timedelta(seconds=10),
            timedelta(seconds=60),
        )

    def freshness(self, age: timedelta = timedelta(seconds=2)):
        observed = SourceTimestamp(
            self.reference.value - age,
            "source", "Etc/UTC", None, 0,
        )
        return assess_freshness(observed, reference_at=self.reference, policy=self.policy)

    def finding(
        self,
        finding_id: str,
        stance: str = "supports",
        *,
        assertion: FindingAssertion | None = None,
        method: MethodIdentity | None = None,
        scope: AnalysisScopeIdentity | None = None,
    ) -> AnalysisFinding:
        if assertion is None:
            assertion = FindingAssertion(
                "proposition-price-above-level",
                "r4",
                stance,  # type: ignore[arg-type]
                CategoricalAssertionValue("above-level", "r1"),
                (self.evidence_left if finding_id == "left" else self.evidence_right,),
                self.interval,
            )
        return AnalysisFinding(
            FindingIdentity(finding_id, "r1"),
            self.claim,
            scope or self.scope,
            "structure",
            "breakout",
            method or self.method,
            (),
            (),
            FindingProvenance((), (), (), (), TemporalProvenance(), "complete", (), ()),
            None,
            assertion,
        )

    def assess(self, left: AnalysisFinding, right: AnalysisFinding, *, freshness=None):
        values = freshness or (
            (left.identity, self.freshness()),
            (right.identity, self.freshness()),
        )
        return assess_same_scope_conflict(left, right, freshness_assessments=values)

    def test_opposing_assertions_remain_unresolved_without_method_provenance(self) -> None:
        left = self.finding("left", "supports")
        right = self.finding("right", "contradicts")
        result = self.assess(left, right)
        self.assertEqual(result.status, "unresolved")
        self.assertEqual(result.reason_code, "METHOD_COMPARISON_UNVALIDATED")
        self.assertEqual(result.evidence_references, ())
        self.assertEqual(result.input_field_paths, ("left.method", "right.method"))

    def test_aligned_assertions_remain_unresolved_without_method_provenance(self) -> None:
        left = self.finding("left", "supports")
        right = self.finding("right", "supports")
        result = self.assess(left, right)
        self.assertEqual(result.status, "unresolved")
        self.assertEqual(result.reason_code, "METHOD_COMPARISON_UNVALIDATED")

    def test_missing_assertion_is_unresolved(self) -> None:
        left = self.finding("left")
        right = replace(self.finding("right"), assertion=None)
        result = self.assess(left, right)
        self.assertEqual(result.status, "unresolved")
        self.assertEqual(result.reason_code, "ASSERTION_MISSING")

    def test_different_proposition_with_same_target_and_scope_is_outside_domain(self) -> None:
        left = self.finding("left")
        assertion = replace(
            self.finding("right").assertion,
            proposition_id="different-proposition",
        )
        right = replace(self.finding("right"), assertion=assertion)
        self.assertIsNone(self.assess(left, right))

    def test_scope_mismatch_is_not_a_comparable_pair(self) -> None:
        left = self.finding("left")
        right = self.finding(
            "right",
            scope=AnalysisScopeIdentity("instrument-x", "r3", "timeframe-h1", "r1"),
        )
        self.assertIsNone(self.assess(left, right))

    def test_method_mismatch_is_unresolved_without_compatibility_policy(self) -> None:
        left = self.finding("left")
        right = self.finding(
            "right",
            method=MethodIdentity("other-method", "v1", "structure", ()),
        )
        result = self.assess(left, right)
        self.assertEqual(result.reason_code, "METHOD_COMPARISON_UNVALIDATED")
        self.assertEqual(result.status, "unresolved")

    def test_declared_parameter_type_differences_do_not_authorize_comparison(self) -> None:
        for left_value, right_value in ((True, 1), (1, 1.0)):
            with self.subTest(left_type=type(left_value), right_type=type(right_value)):
                left_method = MethodIdentity(
                    self.method.method_id,
                    self.method.method_version,
                    self.method.method_family,
                    (MethodParameter("threshold", left_value, None),),
                )
                right_method = MethodIdentity(
                    self.method.method_id,
                    self.method.method_version,
                    self.method.method_family,
                    (MethodParameter("threshold", right_value, None),),
                )
                result = self.assess(
                    self.finding("left", method=left_method),
                    self.finding("right", method=right_method),
                )
                self.assertEqual(result.status, "unresolved")
                self.assertEqual(
                    result.reason_code,
                    "METHOD_COMPARISON_UNVALIDATED",
                )

    def test_exact_typed_method_parameters_do_not_prove_implementation_identity(self) -> None:
        method = MethodIdentity(
            self.method.method_id,
            self.method.method_version,
            self.method.method_family,
            (MethodParameter("threshold", 1, None),),
        )
        result = self.assess(
            self.finding("left", method=method),
            self.finding("right", "contradicts", method=method),
        )
        self.assertEqual(result.status, "unresolved")
        self.assertEqual(result.reason_code, "METHOD_COMPARISON_UNVALIDATED")

    def test_missing_assertion_interval_is_unresolved(self) -> None:
        left = self.finding("left")
        right = self.finding(
            "right",
            assertion=replace(self.finding("right").assertion, reference_interval=None),
        )
        result = self.assess(left, right)
        self.assertEqual(result.reason_code, "ASSERTION_INTERVAL_MISSING")

    def test_different_assertion_intervals_are_unresolved(self) -> None:
        left = self.finding("left")
        other_interval = TemporalIntervalProvenance(
            SourceTimestamp(
                self.start.value + timedelta(minutes=5),
                "exchange", "Etc/UTC", None, 0,
            ),
            SourceTimestamp(
                self.end.value + timedelta(minutes=5),
                "exchange", "Etc/UTC", None, 0,
            ),
        )
        right = self.finding(
            "right",
            assertion=replace(
                self.finding("right").assertion,
                reference_interval=other_interval,
            ),
        )
        result = self.assess(left, right)
        self.assertEqual(result.reason_code, "ASSERTION_INTERVAL_MISMATCH")

    def test_missing_assertion_evidence_is_unresolved(self) -> None:
        left = self.finding(
            "left",
            assertion=replace(
                self.finding("left").assertion,
                evidence_references=(),
            ),
        )
        right = self.finding("right")
        result = self.assess(left, right)
        self.assertEqual(result.reason_code, "ASSERTION_EVIDENCE_MISSING")

    def test_missing_freshness_for_either_finding_is_unresolved(self) -> None:
        left = self.finding("left")
        right = self.finding("right")
        result = self.assess(left, right, freshness=((left.identity, self.freshness()),))
        self.assertEqual(result.reason_code, "FRESHNESS_MISSING")

    def test_stale_or_unknown_freshness_blocks_conflict_classification(self) -> None:
        left = self.finding("left", "supports")
        right = self.finding("right", "contradicts")
        stale = self.freshness(timedelta(seconds=20))
        result = self.assess(
            left, right,
            freshness=((left.identity, stale), (right.identity, self.freshness())),
        )
        self.assertEqual(result.reason_code, "INPUT_STALE")
        unknown = assess_freshness(None, reference_at=self.reference, policy=self.policy)
        result = self.assess(
            left, right,
            freshness=((left.identity, unknown), (right.identity, self.freshness())),
        )
        self.assertEqual(result.reason_code, "FRESHNESS_UNKNOWN")

    def test_numeric_value_difference_is_unresolved_without_comparator_semantics(self) -> None:
        from mt5_human.domain.analysis.finding import NumericAssertionValue

        left_assertion = FindingAssertion(
            "numeric-proposition",
            "r1",
            "supports",
            NumericAssertionValue(1.0, "price", None, None),
            (self.evidence_left,),
            self.interval,
        )
        right_assertion = FindingAssertion(
            "numeric-proposition",
            "r1",
            "contradicts",
            NumericAssertionValue(1.1, "price", None, None),
            (self.evidence_right,),
            self.interval,
        )
        result = self.assess(
            self.finding("left", assertion=left_assertion),
            self.finding("right", assertion=right_assertion),
        )
        self.assertEqual(result.status, "unresolved")
        self.assertEqual(result.reason_code, "ASSERTION_VALUE_INCOMPATIBLE")

    def test_unknown_or_ambiguous_stance_is_unresolved(self) -> None:
        left = self.finding("left", "unknown")
        right = self.finding("right", "supports")
        result = self.assess(left, right)
        self.assertEqual(result.status, "unresolved")
        self.assertEqual(result.reason_code, "ASSERTION_STANCE_NOT_DECISIVE")

    def test_value_object_enforces_status_reason_consistency(self) -> None:
        result = self.assess(
            self.finding("left", "supports"),
            self.finding("right", "contradicts"),
        )
        with self.assertRaisesRegex(ValueError, "consistent status"):
            replace(result, status="consistent")
        with self.assertRaisesRegex(ValueError, "unsupported conflict reason"):
            replace(result, reason_code="UNRECOGNIZED_REASON")

    def test_value_object_requires_canonical_pair_and_input_paths(self) -> None:
        result = self.assess(
            self.finding("left", "supports"),
            self.finding("right", "contradicts"),
        )
        with self.assertRaisesRegex(ValueError, "canonical identity order"):
            replace(
                result,
                left_finding=result.right_finding,
                right_finding=result.left_finding,
            )
        with self.assertRaisesRegex(ValueError, "identify its input fields"):
            replace(result, input_field_paths=())

    def test_assessment_is_symmetric_under_reversed_pair_order(self) -> None:
        left = self.finding("left", "supports")
        right = self.finding("right", "contradicts")
        self.assertEqual(self.assess(left, right), self.assess(right, left))

    def test_unrelated_or_duplicate_freshness_entries_are_rejected(self) -> None:
        left = self.finding("left")
        right = self.finding("right")
        with self.assertRaisesRegex(ValueError, "only reference"):
            self.assess(
                left, right,
                freshness=((self.finding("other").identity, self.freshness()),),
            )
        with self.assertRaisesRegex(ValueError, "one freshness assessment"):
            self.assess(
                left, right,
                freshness=(
                    (left.identity, self.freshness()),
                    (left.identity, self.freshness()),
                ),
            )


if __name__ == "__main__":
    unittest.main()
