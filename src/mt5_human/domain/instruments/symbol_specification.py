"""Canonical intrinsic instrument identity and price-specification semantics.

This model validates values already supplied by an explicitly identified
source. It does not acquire metadata or verify/promote source authority.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


def _require_text(name: str, value: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


def _require_positive_decimal(name: str, value: Decimal | None) -> None:
    if value is None:
        return
    if not isinstance(value, Decimal):
        raise TypeError(f"{name} must be Decimal")
    if not value.is_finite() or value <= 0:
        raise ValueError(f"{name} must be finite and greater than zero")


@dataclass(frozen=True, slots=True)
class SymbolSpecification:
    """Immutable intrinsic instrument facts with explicit, non-interchangeable units.

    Digits, point size, tick size and tick value are independent facts. None
    is inferred from another. Source authority is deliberately not represented
    here; it remains attached to the neutral Contract/evidence envelope.
    """

    instrument_id: str
    revision: str
    price_unit: str
    digits: int | None = None
    point_size: Decimal | None = None
    tick_size: Decimal | None = None
    tick_value: Decimal | None = None
    tick_value_unit: str | None = None
    contract_size: Decimal | None = None
    contract_size_unit: str | None = None

    def __post_init__(self) -> None:
        _require_text("instrument_id", self.instrument_id)
        _require_text("revision", self.revision)
        _require_text("price_unit", self.price_unit)
        if self.digits is not None:
            if isinstance(self.digits, bool) or not isinstance(self.digits, int):
                raise TypeError("digits must be an integer")
            if self.digits < 0:
                raise ValueError("digits must be non-negative")
        for name in ("point_size", "tick_size", "tick_value", "contract_size"):
            _require_positive_decimal(name, getattr(self, name))
        if self.tick_value is not None:
            if self.tick_value_unit is None:
                raise ValueError("tick_value_unit is required when tick_value is present")
            _require_text("tick_value_unit", self.tick_value_unit)
        elif self.tick_value_unit is not None:
            _require_text("tick_value_unit", self.tick_value_unit)
        if self.contract_size is not None:
            if self.contract_size_unit is None:
                raise ValueError("contract_size_unit is required when contract_size is present")
            _require_text("contract_size_unit", self.contract_size_unit)
        elif self.contract_size_unit is not None:
            _require_text("contract_size_unit", self.contract_size_unit)
