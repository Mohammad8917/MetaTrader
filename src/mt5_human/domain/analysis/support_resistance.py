"""Deterministic support/resistance pivot and zone detection.

Primary responsibility: identify confirmed local swing levels and cluster
nearby levels into price zones. Owner: Repository/Project Owner. Public
interfaces: ZoneKind, PriceZone, detect_support_resistance. Consumers:
analysis engine and scenario analysis. Upstream dependency: validated Candle
domain value; prohibited dependencies: terminal, desktop, network and order
execution adapters. Side effects/resources: none. Test boundary:
tests/unit/test_support_resistance.py. Evidence: that unit-test module.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum
from typing import Sequence

from mt5_human.domain.market_data.candle import Candle


class ZoneKind(StrEnum):
    """The market role assigned to a detected price zone."""

    SUPPORT = "support"
    RESISTANCE = "resistance"


@dataclass(frozen=True, slots=True)
class PriceZone:
    """A price interval supported by one or more confirmed swing points."""

    kind: ZoneKind
    lower: Decimal
    upper: Decimal
    level: Decimal
    touches: int

    def __post_init__(self) -> None:
        """Keep zone bounds and touch count internally consistent."""
        if self.lower <= 0 or self.upper <= 0 or self.level <= 0:
            raise ValueError("zone prices must be positive")
        if self.lower > self.level or self.level > self.upper:
            raise ValueError("zone level must be within its bounds")
        if self.touches < 1:
            raise ValueError("touches must be at least one")


def _pivot_levels(
    candles: Sequence[Candle], radius: int
) -> tuple[list[Decimal], list[Decimal]]:
    """Return confirmed swing-low and swing-high prices."""
    supports: list[Decimal] = []
    resistances: list[Decimal] = []
    for index in range(radius, len(candles) - radius):
        current = candles[index]
        left = candles[index - radius : index]
        right = candles[index + 1 : index + radius + 1]
        left_lows = [item.low for item in left]
        right_lows = [item.low for item in right]
        left_highs = [item.high for item in left]
        right_highs = [item.high for item in right]
        if current.low <= min(left_lows) and current.low < min(right_lows):
            supports.append(current.low)
        if current.high >= max(left_highs) and current.high > max(right_highs):
            resistances.append(current.high)
    return supports, resistances


def _cluster(
    kind: ZoneKind, levels: list[Decimal], tolerance: Decimal, minimum_touches: int
) -> list[PriceZone]:
    """Cluster sorted pivot prices without merging across the tolerance."""
    if not levels:
        return []
    ordered = sorted(levels)
    clusters: list[list[Decimal]] = []
    current_cluster = [ordered[0]]
    for level in ordered[1:]:
        if level - current_cluster[-1] <= tolerance:
            current_cluster.append(level)
        else:
            clusters.append(current_cluster)
            current_cluster = [level]
    clusters.append(current_cluster)

    zones: list[PriceZone] = []
    for cluster in clusters:
        if len(cluster) < minimum_touches:
            continue
        lower = cluster[0]
        upper = cluster[-1]
        center = sum(cluster, start=Decimal(0)) / Decimal(len(cluster))
        zones.append(
            PriceZone(
                kind=kind,
                lower=lower,
                upper=upper,
                level=center,
                touches=len(cluster),
            )
        )
    return zones


def detect_support_resistance(
    candles: Sequence[Candle],
    *,
    pivot_radius: int = 2,
    tolerance: Decimal = Decimal("0.001"),
    minimum_touches: int = 2,
) -> tuple[PriceZone, ...]:
    """Detect confirmed swing zones from chronological OHLC candles.

    The caller must supply candles in strictly increasing timestamp order.
    Results are observations, not trade recommendations or orders.
    """
    if pivot_radius < 1:
        raise ValueError("pivot_radius must be at least one")
    if not isinstance(tolerance, Decimal):
        raise TypeError("tolerance must be a Decimal instance")
    if not tolerance.is_finite() or tolerance <= 0:
        raise ValueError("tolerance must be finite and positive")
    if minimum_touches < 1:
        raise ValueError("minimum_touches must be at least one")
    if any(
        candles[index - 1].timestamp >= candles[index].timestamp
        for index in range(1, len(candles))
    ):
        raise ValueError("candles must be strictly chronological")

    if len(candles) < (2 * pivot_radius) + 1:
        return ()

    supports, resistances = _pivot_levels(candles, pivot_radius)
    zones = _cluster(ZoneKind.SUPPORT, supports, tolerance, minimum_touches)
    zones.extend(_cluster(ZoneKind.RESISTANCE, resistances, tolerance, minimum_touches))
    return tuple(sorted(zones, key=lambda zone: (zone.lower, zone.kind.value)))
