"""Executable tests for deterministic market-observation freshness policy."""

from __future__ import annotations

import unittest
from datetime import datetime, timedelta, timezone

from mt5_human.domain.market_data.data_freshness import (
    FreshnessAssessment,
    FreshnessPolicy,
    assess_freshness,
)
from mt5_human.domain.market_data.temporal import SourceTimestamp


class FreshnessPolicyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.reference = SourceTimestamp(
            datetime(2026, 12, 27, 12, 0, tzinfo=timezone.utc),
            source_clock_id="test-reference-clock",
            source_timezone_id="Etc/UTC",
            source_utc_offset_seconds=0,
        )
        self.policy = FreshnessPolicy(
            "quote-freshness",
            "v1",
            timedelta(seconds=5),
            timedelta(seconds=30),
        )

    def timestamp(self, age: timedelta) -> SourceTimestamp:
        return SourceTimestamp(
            self.reference.value - age,
            source_clock_id="test-source-clock",
            source_timezone_id="Etc/UTC",
            source_utc_offset_seconds=0,
        )

    def test_exact_current_limit_is_current(self) -> None:
        result = assess_freshness(
            self.timestamp(timedelta(seconds=5)),
            reference_at=self.reference,
            policy=self.policy,
        )
        self.assertEqual(result.status, "current")
        self.assertEqual(result.reason_code, "CURRENT_WITHIN_LIMIT")
        self.assertEqual(result.age, timedelta(seconds=5))

    def test_just_above_current_limit_is_stale(self) -> None:
        result = assess_freshness(
            self.timestamp(timedelta(seconds=5, microseconds=1)),
            reference_at=self.reference,
            policy=self.policy,
        )
        self.assertEqual(result.status, "stale")
        self.assertEqual(result.reason_code, "STALE_EXCEEDS_CURRENT_LIMIT")

    def test_exact_expiry_limit_remains_stale(self) -> None:
        result = assess_freshness(
            self.timestamp(timedelta(seconds=30)),
            reference_at=self.reference,
            policy=self.policy,
        )
        self.assertEqual(result.status, "stale")
        self.assertEqual(result.reason_code, "STALE_EXCEEDS_CURRENT_LIMIT")

    def test_age_beyond_expiry_limit_is_expired(self) -> None:
        result = assess_freshness(
            self.timestamp(timedelta(seconds=30, microseconds=1)),
            reference_at=self.reference,
            policy=self.policy,
        )
        self.assertEqual(result.status, "expired")
        self.assertEqual(result.reason_code, "EXPIRED_EXCEEDS_EXPIRY_LIMIT")

    def test_missing_observation_timestamp_is_unknown(self) -> None:
        result = assess_freshness(
            None,
            reference_at=self.reference,
            policy=self.policy,
        )
        self.assertEqual(result.status, "unknown")
        self.assertEqual(result.reason_code, "UNKNOWN_TIMESTAMP_MISSING")
        self.assertIsNone(result.age)

    def test_future_observation_timestamp_is_unknown(self) -> None:
        future = SourceTimestamp(
            self.reference.value + timedelta(seconds=1),
            source_clock_id="future-source-clock",
            source_timezone_id="Etc/UTC",
            source_utc_offset_seconds=0,
        )
        result = assess_freshness(
            future,
            reference_at=self.reference,
            policy=self.policy,
        )
        self.assertEqual(result.status, "unknown")
        self.assertEqual(result.reason_code, "UNKNOWN_TIMESTAMP_IN_FUTURE")
        self.assertEqual(result.age, timedelta(seconds=-1))

    def test_assessment_is_deterministic_for_explicit_reference(self) -> None:
        observed = self.timestamp(timedelta(seconds=12))
        first = assess_freshness(
            observed,
            reference_at=self.reference,
            policy=self.policy,
        )
        second = assess_freshness(
            observed,
            reference_at=self.reference,
            policy=self.policy,
        )
        self.assertEqual(first, second)
        self.assertEqual(first.policy.policy_version, "v1")

    def test_policy_rejects_negative_threshold(self) -> None:
        with self.assertRaisesRegex(ValueError, "cannot be negative"):
            FreshnessPolicy(
                "invalid",
                "v1",
                timedelta(seconds=-1),
                timedelta(seconds=30),
            )

    def test_policy_rejects_expiry_before_current_limit(self) -> None:
        with self.assertRaisesRegex(ValueError, "greater than or equal"):
            FreshnessPolicy(
                "invalid",
                "v1",
                timedelta(seconds=30),
                timedelta(seconds=5),
            )

    def test_policy_requires_versioned_identity(self) -> None:
        with self.assertRaisesRegex(ValueError, "policy_version"):
            FreshnessPolicy(
                "freshness",
                " ",
                timedelta(seconds=5),
                timedelta(seconds=30),
            )

    def test_assessment_rejects_inconsistent_manual_result(self) -> None:
        with self.assertRaisesRegex(ValueError, "inconsistent"):
            FreshnessAssessment(
                status="current",
                reason_code="EXPIRED_EXCEEDS_EXPIRY_LIMIT",
                observed_at=self.timestamp(timedelta(seconds=40)),
                reference_at=self.reference,
                age=timedelta(seconds=40),
                policy=self.policy,
            )


if __name__ == "__main__":
    unittest.main()
