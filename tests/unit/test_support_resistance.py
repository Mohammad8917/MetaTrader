"""Unit tests for validated candles and deterministic price-zone detection.

Test layer: unit. Owner: Repository/Project Owner. External systems: none.
"""
from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest

from mt5_human.domain.analysis.support_resistance import (
    PriceZone,
    ZoneKind,
    detect_support_resistance,
)
from mt5_human.domain.market_data.candle import Candle


def make_candle(
    minute: int,
    low: str,
    high: str,
    *,
    open_price: str | None = None,
    close: str | None = None,
    volume: Decimal | None = None,
) -> Candle:
    low_value = Decimal(low)
    high_value = Decimal(high)
    opening = Decimal(open_price) if open_price is not None else low_value
    closing = Decimal(close) if close is not None else high_value
    return Candle(
        timestamp=datetime(2026, 1, 1, tzinfo=UTC) + timedelta(minutes=minute),
        open=opening,
        high=high_value,
        low=low_value,
        close=closing,
        volume=volume,
    )


def sample_series() -> list[Candle]:
    return [
        make_candle(0, "9", "11"),
        make_candle(1, "8", "12"),
        make_candle(2, "7", "13"),
        make_candle(3, "8", "12"),
        make_candle(4, "9", "11"),
        make_candle(5, "8", "12"),
        make_candle(6, "7.001", "13.001"),
        make_candle(7, "8", "12"),
        make_candle(8, "9", "11"),
    ]


def test_candle_accepts_valid_timezone_aware_ohlc_and_optional_volume() -> None:
    candle = make_candle(0, "10", "12", open_price="11", close="11.5", volume=Decimal("0"))
    assert candle.low == Decimal("10")
    assert candle.volume == Decimal("0")


@pytest.mark.parametrize(
    ("kwargs", "error", "message"),
    [
        ({"timestamp": datetime(2026, 1, 1)}, ValueError, "timezone-aware"),
        ({"open": 10}, TypeError, "Decimal"),
        ({"high": Decimal("NaN")}, ValueError, "finite"),
        ({"low": Decimal("0")}, ValueError, "positive"),
        ({"low": Decimal("10"), "open": Decimal("9")}, ValueError, "low"),
        ({"high": Decimal("9"), "close": Decimal("10")}, ValueError, "high"),
        ({"low": Decimal("12"), "high": Decimal("11")}, ValueError, "low"),
        ({"volume": 2}, TypeError, "volume"),
        ({"volume": Decimal("-1")}, ValueError, "volume"),
        ({"volume": Decimal("Infinity")}, ValueError, "volume"),
    ],
)
def test_candle_rejects_invalid_values(
    kwargs: dict[str, object], error: type[Exception], message: str
) -> None:
    values: dict[str, object] = {
        "timestamp": datetime(2026, 1, 1, tzinfo=UTC),
        "open": Decimal("10"),
        "high": Decimal("11"),
        "low": Decimal("9"),
        "close": Decimal("10"),
        "volume": None,
    }
    values.update(kwargs)
    with pytest.raises(error, match=message):
        Candle(**values)  # type: ignore[arg-type]


def test_price_zone_rejects_inconsistent_bounds_and_touch_count() -> None:
    with pytest.raises(ValueError, match="within its bounds"):
        PriceZone(ZoneKind.SUPPORT, Decimal("10"), Decimal("12"), Decimal("13"), 2)
    with pytest.raises(ValueError, match="at least one"):
        PriceZone(ZoneKind.SUPPORT, Decimal("10"), Decimal("12"), Decimal("11"), 0)
    with pytest.raises(ValueError, match="positive"):
        PriceZone(ZoneKind.SUPPORT, Decimal("0"), Decimal("1"), Decimal("0.5"), 2)


def test_detects_and_clusters_repeated_support_and_resistance_pivots() -> None:
    zones = detect_support_resistance(
        sample_series(), pivot_radius=1, tolerance=Decimal("0.01"), minimum_touches=2
    )
    assert len(zones) == 2
    assert zones[0].kind is ZoneKind.SUPPORT
    assert zones[0].touches == 2
    assert zones[0].lower == Decimal("7")
    assert zones[1].kind is ZoneKind.RESISTANCE
    assert zones[1].touches == 2
    assert zones[1].upper == Decimal("13.001")


def test_returns_no_zone_when_history_is_too_short_or_pivots_are_unconfirmed() -> None:
    assert detect_support_resistance(sample_series()[:2], pivot_radius=2) == ()
    flat = [make_candle(index, "10", "11") for index in range(5)]
    assert detect_support_resistance(flat, pivot_radius=1) == ()


def test_filters_single_touch_levels_and_handles_empty_pivot_sets() -> None:
    zones = detect_support_resistance(
        sample_series(), pivot_radius=1, tolerance=Decimal("0.01"), minimum_touches=3
    )
    assert zones == ()
    assert detect_support_resistance([], pivot_radius=1) == ()


@pytest.mark.parametrize(
    ("kwargs", "error", "message"),
    [
        ({"pivot_radius": 0}, ValueError, "pivot_radius"),
        ({"tolerance": 1}, TypeError, "Decimal"),
        ({"tolerance": Decimal("0")}, ValueError, "tolerance"),
        ({"tolerance": Decimal("NaN")}, ValueError, "tolerance"),
        ({"minimum_touches": 0}, ValueError, "minimum_touches"),
    ],
)
def test_detect_support_resistance_rejects_invalid_parameters(
    kwargs: dict[str, object], error: type[Exception], message: str
) -> None:
    with pytest.raises(error, match=message):
        detect_support_resistance(sample_series(), **kwargs)  # type: ignore[arg-type]


def test_rejects_non_chronological_candles() -> None:
    candles = sample_series()
    candles[1] = make_candle(0, "8", "12")
    with pytest.raises(ValueError, match="chronological"):
        detect_support_resistance(candles, pivot_radius=1)
