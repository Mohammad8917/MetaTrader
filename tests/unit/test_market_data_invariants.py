"""Unit tests for canonical market-data and price-series identity invariants."""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError

from mt5_human.domain.market_data.price_series import (
    PriceSeriesIdentity,
    SourceRecordIdentity,
)


class PriceSeriesIdentityTests(unittest.TestCase):
    def setUp(self) -> None:
        self.series = PriceSeriesIdentity(
            "series-eurusd-m1",
            "r3",
            "instrument-eurusd",
            "r2",
            "timeframe-m1",
            "r1",
            "visual-source",
            "r1",
            "price",
        )
        self.record = SourceRecordIdentity(
            "visual-source", "r1", "frame-31", "r4"
        )

    def test_series_identity_preserves_all_scope_and_revision_fields(self) -> None:
        self.assertEqual(self.series.series_revision, "r3")
        self.assertEqual(self.series.instrument_revision, "r2")
        self.assertEqual(self.series.timeframe_revision, "r1")
        self.assertEqual(self.series.source_revision, "r1")
        self.assertEqual(self.series.unit, "price")

    def test_source_record_identity_preserves_source_and_record_revisions(self) -> None:
        self.assertEqual(self.record.source_revision, "r1")
        self.assertEqual(self.record.record_revision, "r4")

    def test_blank_identity_fields_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            SourceRecordIdentity("", "r1", "record-1", "r1")
        with self.assertRaises(ValueError):
            PriceSeriesIdentity(
                "series-1", "r1", "instrument-1", "r1",
                "timeframe-1", "r1", "source-1", "r1", "",
            )

    def test_identity_values_are_frozen(self) -> None:
        with self.assertRaises(FrozenInstanceError):
            self.series.series_id = "mutated"  # type: ignore[misc]


if __name__ == "__main__":
    unittest.main()
