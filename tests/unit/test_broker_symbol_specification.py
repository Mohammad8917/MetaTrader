"""Behavioral tests for instrument metadata contracts and Domain invariants."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from decimal import Decimal

from mt5_human.contracts.instruments import (
    InstrumentFieldStatus,
    InstrumentSpecificationData,
)
from mt5_human.domain.instruments.symbol_specification import SymbolSpecification


class InstrumentContractTests(unittest.TestCase):
    def test_visual_metadata_requires_frame_observation_time(self) -> None:
        with self.assertRaisesRegex(ValueError, "observed_at"):
            InstrumentSpecificationData(
                "EURUSD", "r1", "mt5-frame", "r2",
                "VISUALLY_OBSERVED", "complete",
            )

    def test_user_configured_metadata_requires_configuration_time(self) -> None:
        with self.assertRaisesRegex(ValueError, "configured_at"):
            InstrumentSpecificationData(
                "EURUSD", "r1", "user", "r1",
                "USER_CONFIGURED", "partial",
            )

    def test_external_approval_requires_explicit_reference(self) -> None:
        with self.assertRaisesRegex(ValueError, "approval_reference"):
            InstrumentSpecificationData(
                "EURUSD", "r1", "external-source", "r1",
                "EXTERNALLY_APPROVED", "complete",
            )

    def test_provenance_and_field_states_are_preserved(self) -> None:
        observed = datetime(2026, 12, 27, 10, tzinfo=timezone.utc)
        record = InstrumentSpecificationData(
            instrument_id="EURUSD",
            instrument_revision="spec-r3",
            source_id="visible-symbol-properties",
            source_revision="frame-r8",
            authority="VISUALLY_OBSERVED",
            status="partial",
            price_unit="EUR/USD",
            tick_size=Decimal("0.00001"),
            observed_at=observed,
            field_states=(InstrumentFieldStatus("tick_value", "unknown", "not_visible"),),
        )
        self.assertEqual(record.authority, "VISUALLY_OBSERVED")
        self.assertEqual(record.tick_size, Decimal("0.00001"))
        self.assertEqual(record.field_states[0].state, "unknown")

    def test_duplicate_field_state_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "duplicate"):
            InstrumentSpecificationData(
                "EURUSD", "r1", "source", "r1",
                "USER_CONFIGURED", "partial",
                configured_at=datetime(2026, 12, 27, tzinfo=timezone.utc),
                field_states=(
                    InstrumentFieldStatus("tick_size", "present"),
                    InstrumentFieldStatus("tick_size", "unknown"),
                ),
            )

    def test_naive_provenance_timestamp_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "timezone-aware"):
            InstrumentSpecificationData(
                "EURUSD", "r1", "user", "r1",
                "USER_CONFIGURED", "complete",
                configured_at=datetime(2026, 12, 27),
            )


class SymbolSpecificationTests(unittest.TestCase):
    def test_independent_precision_and_tick_facts_are_preserved(self) -> None:
        specification = SymbolSpecification(
            instrument_id="EURUSD",
            revision="r4",
            price_unit="EUR/USD",
            digits=5,
            point_size=Decimal("0.00001"),
            tick_size=Decimal("0.00005"),
            tick_value=Decimal("0.50"),
            tick_value_unit="USD/tick",
            contract_size=Decimal("100000"),
            contract_size_unit="EUR/lot",
        )
        self.assertEqual(specification.digits, 5)
        self.assertEqual(specification.point_size, Decimal("0.00001"))
        self.assertEqual(specification.tick_size, Decimal("0.00005"))

    def test_tick_size_is_not_inferred_from_digits_or_point_size(self) -> None:
        specification = SymbolSpecification(
            "EURUSD", "r1", "EUR/USD",
            digits=5, point_size=Decimal("0.00001"),
        )
        self.assertIsNone(specification.tick_size)

    def test_non_decimal_numeric_values_are_rejected(self) -> None:
        with self.assertRaises(TypeError):
            SymbolSpecification("EURUSD", "r1", "EUR/USD", tick_size=0.00001)  # type: ignore[arg-type]

    def test_non_positive_or_non_finite_tick_size_is_rejected(self) -> None:
        for value in (Decimal("0"), Decimal("-0.1"), Decimal("NaN"), Decimal("Infinity")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                SymbolSpecification("EURUSD", "r1", "EUR/USD", tick_size=value)

    def test_tick_value_requires_explicit_unit(self) -> None:
        with self.assertRaisesRegex(ValueError, "tick_value_unit"):
            SymbolSpecification(
                "EURUSD", "r1", "EUR/USD", tick_value=Decimal("1")
            )

    def test_boolean_digits_are_not_accepted_as_integers(self) -> None:
        with self.assertRaises(TypeError):
            SymbolSpecification("EURUSD", "r1", "EUR/USD", digits=True)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
