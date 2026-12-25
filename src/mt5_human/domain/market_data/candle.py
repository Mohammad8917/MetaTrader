"""Validated immutable OHLC candle.

Primary responsibility: enforce the market-candle value invariants at the domain
boundary. Owner: Repository/Project Owner. Public interface: Candle. Consumers:
market-data and analysis domain modules. Dependencies: Python standard library
only. Side effects/resources: none. Test boundary: tests/unit. Evidence:
tests/unit/test_support_resistance.py.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass(frozen=True, slots=True)
class Candle:
    """An OHLC candle whose timestamp and numeric values are validated."""

    timestamp: datetime
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    volume: Decimal | None = None

    def __post_init__(self) -> None:
        """Reject timestamps and prices that cannot represent a valid candle."""
        if self.timestamp.tzinfo is None or self.timestamp.utcoffset() is None:
            raise ValueError("timestamp must be timezone-aware")

        prices = (self.open, self.high, self.low, self.close)
        if any(not isinstance(price, Decimal) for price in prices):
            raise TypeError("OHLC values must be Decimal instances")
        if any(not price.is_finite() for price in prices):
            raise ValueError("OHLC values must be finite")
        if any(price <= 0 for price in prices):
            raise ValueError("OHLC values must be positive")
        if self.low > min(self.open, self.close):
            raise ValueError("low must not exceed open or close")
        if self.high < max(self.open, self.close):
            raise ValueError("high must not be below open or close")
        if self.low > self.high:
            raise ValueError("low must not exceed high")
        if self.volume is not None:
            if not isinstance(self.volume, Decimal):
                raise TypeError("volume must be a Decimal instance or None")
            if not self.volume.is_finite() or self.volume < 0:
                raise ValueError("volume must be finite and non-negative")
