"""Pure domain policy for deterministic market-observation freshness.

Freshness is evaluated only from explicit source timestamps, a caller-supplied
reference instant, and a versioned threshold policy. This module never reads a
clock, acquires data, interprets market sessions, or repairs missing evidence.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import timedelta
from typing import Literal

from mt5_human.domain.market_data.temporal import SourceTimestamp, age_at

FreshnessStatus = Literal["current", "stale", "expired", "unknown"]
FreshnessReasonCode = Literal[
    "CURRENT_WITHIN_LIMIT",
    "STALE_EXCEEDS_CURRENT_LIMIT",
    "EXPIRED_EXCEEDS_EXPIRY_LIMIT",
    "UNKNOWN_TIMESTAMP_MISSING",
    "UNKNOWN_TIMESTAMP_IN_FUTURE",
]


def _require_text(name: str, value: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


@dataclass(frozen=True, slots=True)
class FreshnessPolicy:
    """Versioned, caller-selected freshness and expiry thresholds."""

    policy_id: str
    policy_version: str
    current_limit: timedelta
    expiry_limit: timedelta

    def __post_init__(self) -> None:
        _require_text("policy_id", self.policy_id)
        _require_text("policy_version", self.policy_version)
        if not isinstance(self.current_limit, timedelta):
            raise TypeError("current_limit must be a timedelta")
        if not isinstance(self.expiry_limit, timedelta):
            raise TypeError("expiry_limit must be a timedelta")
        if self.current_limit < timedelta(0):
            raise ValueError("current_limit cannot be negative")
        if self.expiry_limit < timedelta(0):
            raise ValueError("expiry_limit cannot be negative")
        if self.expiry_limit < self.current_limit:
            raise ValueError("expiry_limit must be greater than or equal to current_limit")


@dataclass(frozen=True, slots=True)
class FreshnessAssessment:
    """One reproducible freshness result with source and policy provenance."""

    status: FreshnessStatus
    reason_code: FreshnessReasonCode
    observed_at: SourceTimestamp | None
    reference_at: SourceTimestamp
    age: timedelta | None
    policy: FreshnessPolicy

    def __post_init__(self) -> None:
        if self.status not in ("current", "stale", "expired", "unknown"):
            raise ValueError("unsupported freshness status")
        if not isinstance(self.reference_at, SourceTimestamp):
            raise TypeError("reference_at must be a SourceTimestamp")
        if self.observed_at is not None and not isinstance(
            self.observed_at, SourceTimestamp
        ):
            raise TypeError("observed_at must be a SourceTimestamp or None")
        if not isinstance(self.policy, FreshnessPolicy):
            raise TypeError("policy must be a FreshnessPolicy")

        if self.observed_at is None:
            expected = ("unknown", "UNKNOWN_TIMESTAMP_MISSING", None)
        else:
            if not isinstance(self.age, timedelta):
                raise TypeError("age must be a timedelta when observed_at is supplied")
            if self.age < timedelta(0):
                expected = ("unknown", "UNKNOWN_TIMESTAMP_IN_FUTURE", self.age)
            elif self.age <= self.policy.current_limit:
                expected = ("current", "CURRENT_WITHIN_LIMIT", self.age)
            elif self.age <= self.policy.expiry_limit:
                expected = ("stale", "STALE_EXCEEDS_CURRENT_LIMIT", self.age)
            else:
                expected = ("expired", "EXPIRED_EXCEEDS_EXPIRY_LIMIT", self.age)

        if (self.status, self.reason_code, self.age) != expected:
            raise ValueError("freshness assessment is inconsistent with its inputs")


def assess_freshness(
    observed_at: SourceTimestamp | None,
    *,
    reference_at: SourceTimestamp,
    policy: FreshnessPolicy,
) -> FreshnessAssessment:
    """Classify one timestamp against explicit, versioned age thresholds.

    Boundary semantics are exact: age <= current_limit is current;
    current_limit < age <= expiry_limit is stale; age > expiry_limit is
    expired. A missing or future observation timestamp is unknown, never
    silently repaired or treated as current.
    """
    if observed_at is not None and not isinstance(observed_at, SourceTimestamp):
        raise TypeError("observed_at must be a SourceTimestamp or None")
    if not isinstance(reference_at, SourceTimestamp):
        raise TypeError("reference_at must be a SourceTimestamp")
    if not isinstance(policy, FreshnessPolicy):
        raise TypeError("policy must be a FreshnessPolicy")

    if observed_at is None:
        return FreshnessAssessment(
            status="unknown",
            reason_code="UNKNOWN_TIMESTAMP_MISSING",
            observed_at=None,
            reference_at=reference_at,
            age=None,
            policy=policy,
        )

    age = age_at(
        reference_at.value,
        observed_at.value,
        reference_ambiguous_fold=reference_at.ambiguous_fold,
        observed_ambiguous_fold=observed_at.ambiguous_fold,
    )
    if age < timedelta(0):
        status: FreshnessStatus = "unknown"
        reason: FreshnessReasonCode = "UNKNOWN_TIMESTAMP_IN_FUTURE"
    elif age <= policy.current_limit:
        status = "current"
        reason = "CURRENT_WITHIN_LIMIT"
    elif age <= policy.expiry_limit:
        status = "stale"
        reason = "STALE_EXCEEDS_CURRENT_LIMIT"
    else:
        status = "expired"
        reason = "EXPIRED_EXCEEDS_EXPIRY_LIMIT"

    return FreshnessAssessment(
        status=status,
        reason_code=reason,
        observed_at=observed_at,
        reference_at=reference_at,
        age=age,
        policy=policy,
    )
