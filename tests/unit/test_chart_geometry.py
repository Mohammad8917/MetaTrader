"""Behavioral tests for price- and time-axis scale descriptions."""

from __future__ import annotations

import unittest
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from decimal import Decimal

from mt5_human.domain.charts.geometry.scale import (
    BarSlotAnchor,
    PriceAxisScale,
    TimeAxisScale,
)


class PriceAxisScaleTests(unittest.TestCase):
    def test_linear_scale_preserves_decimal_bounds_and_unit(self) -> None:
        scale = PriceAxisScale(
            "price-1", Decimal("1.08000"), Decimal("1.09000"), "EUR/USD"
        )
        self.assertEqual(scale.mode, "linear")
        self.assertEqual(scale.lower_bound, Decimal("1.08000"))
        self.assertEqual(scale.price_unit, "EUR/USD")

    def test_logarithmic_scale_accepts_positive_bounds(self) -> None:
        scale = PriceAxisScale(
            "price-log", Decimal("0.01"), Decimal("100"), "index", "logarithmic"
        )
        self.assertEqual(scale.mode, "logarithmic")

    def test_rejects_non_decimal_bounds(self) -> None:
        with self.assertRaises(TypeError):
            PriceAxisScale("p", 1.0, Decimal("2"), "unit")  # type: ignore[arg-type]

    def test_rejects_non_finite_bounds(self) -> None:
        with self.assertRaisesRegex(ValueError, "finite"):
            PriceAxisScale("p", Decimal("NaN"), Decimal("2"), "unit")

    def test_rejects_equal_or_reversed_bounds(self) -> None:
        for lower, upper in (
            (Decimal("2"), Decimal("2")),
            (Decimal("3"), Decimal("2")),
        ):
            with self.subTest(lower=lower, upper=upper):
                with self.assertRaisesRegex(ValueError, "strictly increasing"):
                    PriceAxisScale("p", lower, upper, "unit")

    def test_logarithmic_scale_rejects_zero_or_negative_lower_bound(self) -> None:
        with self.assertRaisesRegex(ValueError, "positive"):
            PriceAxisScale(
                "p", Decimal("0"), Decimal("2"), "unit", "logarithmic"
            )

    def test_rejects_unknown_mode_and_empty_identity(self) -> None:
        with self.assertRaisesRegex(ValueError, "unsupported"):
            PriceAxisScale("p", Decimal("1"), Decimal("2"), "unit", "symlog")  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "scale_id"):
            PriceAxisScale("", Decimal("1"), Decimal("2"), "unit")


class TimeAxisScaleTests(unittest.TestCase):
    def setUp(self) -> None:
        self.start = datetime(2026, 12, 1, tzinfo=timezone.utc)
        self.end = datetime(2026, 12, 2, tzinfo=timezone.utc)

    def test_elapsed_time_scale_has_explicit_aware_bounds(self) -> None:
        scale = TimeAxisScale("time-1", self.start, self.end, "elapsed_time")
        self.assertEqual(scale.mode, "elapsed_time")
        self.assertEqual(scale.visible_start, self.start)

    def test_elapsed_time_rejects_bar_identity_or_anchors(self) -> None:
        anchor = BarSlotAnchor(0, self.start, Decimal("0"), "bar_open_time")
        with self.assertRaisesRegex(ValueError, "series/frame"):
            TimeAxisScale(
                "t", self.start, self.end, "elapsed_time", series_id="series"
            )
        with self.assertRaisesRegex(ValueError, "anchors"):
            TimeAxisScale(
                "t", self.start, self.end, "elapsed_time",
                bar_slot_anchors=(anchor,),
            )

    def test_rejects_naive_or_inverted_time_bounds(self) -> None:
        with self.assertRaisesRegex(ValueError, "timezone-aware"):
            TimeAxisScale(
                "t", datetime(2026, 12, 1), self.end, "elapsed_time"
            )
        with self.assertRaisesRegex(ValueError, "strictly increasing"):
            TimeAxisScale("t", self.end, self.start, "elapsed_time")

    def test_elapsed_time_compares_ambiguous_dst_times_by_utc_instant(self) -> None:
        berlin = ZoneInfo("Europe/Berlin")
        first = datetime(2026, 10, 25, 2, 30, tzinfo=berlin, fold=0)
        second = datetime(2026, 10, 25, 2, 30, tzinfo=berlin, fold=1)

        scale = TimeAxisScale("dst", first, second, "elapsed_time")

        self.assertEqual(scale.visible_start, first)
        self.assertEqual(scale.visible_end, second)
        self.assertEqual(
            second.astimezone(timezone.utc) - first.astimezone(timezone.utc),
            timedelta(hours=1),
        )

    def test_bar_slot_anchor_order_uses_utc_instants_across_dst_fold(self) -> None:
        berlin = ZoneInfo("Europe/Berlin")
        first_time = datetime(2026, 10, 25, 2, 30, tzinfo=berlin, fold=0)
        second_time = datetime(2026, 10, 25, 2, 30, tzinfo=berlin, fold=1)
        anchors = (
            BarSlotAnchor(10, first_time, Decimal("0"), "bar_open_time"),
            BarSlotAnchor(11, second_time, Decimal("1"), "bar_open_time"),
        )

        scale = TimeAxisScale(
            "dst-slots", first_time, second_time, "bar_slots",
            series_id="series", frame_id="frame", bar_slot_anchors=anchors,
        )

        self.assertEqual(len(scale.bar_slot_anchors), 2)

    def test_bar_slots_reject_reverse_utc_instant_order_even_if_wall_time_increases(
        self,
    ) -> None:
        berlin = ZoneInfo("Europe/Berlin")
        later_instant = datetime(2026, 10, 25, 2, 45, tzinfo=berlin, fold=1)
        earlier_instant = datetime(2026, 10, 25, 2, 50, tzinfo=berlin, fold=0)
        anchors = (
            BarSlotAnchor(10, later_instant, Decimal("0"), "bar_open_time"),
            BarSlotAnchor(11, earlier_instant, Decimal("1"), "bar_open_time"),
        )

        with self.assertRaisesRegex(ValueError, "timestamps"):
            TimeAxisScale(
                "dst-invalid", earlier_instant, later_instant, "bar_slots",
                series_id="series", frame_id="frame", bar_slot_anchors=anchors,
            )

    def test_bar_slots_reject_mixed_timestamp_roles(self) -> None:
        anchors = (
            BarSlotAnchor(1, self.start, Decimal("0"), "bar_open_time"),
            BarSlotAnchor(2, self.end, Decimal("1"), "bar_close_time"),
        )

        with self.assertRaisesRegex(ValueError, "consistent timestamp role"):
            TimeAxisScale(
                "mixed-role", self.start, self.end, "bar_slots",
                series_id="series", frame_id="frame", bar_slot_anchors=anchors,
            )

    def test_bar_slot_anchor_requires_explicit_timestamp_role(self) -> None:
        with self.assertRaises(TypeError):
            BarSlotAnchor(1, self.start, Decimal("0"))  # type: ignore[call-arg]
    def test_bar_slot_anchor_rejects_unknown_timestamp_role(self) -> None:
        with self.assertRaisesRegex(ValueError, "unsupported bar timestamp role"):
            BarSlotAnchor(
                1, self.start, Decimal("0"), "unspecified"  # type: ignore[arg-type]
            )

    def test_bar_slots_preserve_session_gap_without_elapsed_time_assumption(
        self,
    ) -> None:
        first = BarSlotAnchor(10, self.start, Decimal("0"), "bar_open_time")
        second = BarSlotAnchor(
            11, self.start + timedelta(hours=23), Decimal("1"), "bar_open_time"
        )
        scale = TimeAxisScale(
            "t", self.start, self.end, "bar_slots",
            series_id="EURUSD:M5", frame_id="frame-1",
            bar_slot_anchors=(first, second),
        )
        self.assertEqual(
            scale.bar_slot_anchors[1].timestamp - scale.bar_slot_anchors[0].timestamp,
            timedelta(hours=23),
        )
        self.assertEqual(
            scale.bar_slot_anchors[1].slot_position
            - scale.bar_slot_anchors[0].slot_position,
            Decimal("1"),
        )

    def test_bar_slots_require_two_anchors_and_identity(self) -> None:
        one = BarSlotAnchor(0, self.start, Decimal("0"), "bar_open_time")
        with self.assertRaisesRegex(ValueError, "at least two"):
            TimeAxisScale(
                "t", self.start, self.end, "bar_slots",
                series_id="s", frame_id="f", bar_slot_anchors=(one,),
            )
        two = BarSlotAnchor(1, self.end, Decimal("1"), "bar_open_time")
        with self.assertRaisesRegex(ValueError, "series_id"):
            TimeAxisScale(
                "t", self.start, self.end, "bar_slots",
                frame_id="f", bar_slot_anchors=(one, two),
            )

    def test_bar_slots_require_strictly_increasing_index_time_and_slot(self) -> None:
        first = BarSlotAnchor(1, self.start, Decimal("0"), "bar_open_time")
        invalid_pairs = (
            (first, BarSlotAnchor(1, self.end, Decimal("1"), "bar_open_time")),
            (first, BarSlotAnchor(2, self.start, Decimal("1"), "bar_open_time")),
            (first, BarSlotAnchor(2, self.end, Decimal("0"), "bar_open_time")),
        )
        for anchors in invalid_pairs:
            with self.subTest(anchors=anchors):
                with self.assertRaises(ValueError):
                    TimeAxisScale(
                        "t", self.start, self.end, "bar_slots",
                        series_id="s", frame_id="f",
                        bar_slot_anchors=anchors,
                    )

    def test_bar_slot_anchor_must_be_inside_visible_time_domain(self) -> None:
        anchors = (
            BarSlotAnchor(
                1, self.start - timedelta(seconds=1), Decimal("0"), "bar_open_time"
            ),
            BarSlotAnchor(2, self.end, Decimal("1"), "bar_open_time"),
        )
        with self.assertRaisesRegex(ValueError, "outside visible bounds"):
            TimeAxisScale(
                "t", self.start, self.end, "bar_slots",
                series_id="s", frame_id="f", bar_slot_anchors=anchors,
            )

    def test_rejects_non_tuple_or_invalid_anchor_collection(self) -> None:
        with self.assertRaisesRegex(TypeError, "tuple"):
            TimeAxisScale(
                "t", self.start, self.end, "bar_slots",
                series_id="s", frame_id="f",
                bar_slot_anchors=[  # type: ignore[arg-type]
                    BarSlotAnchor(1, self.start, Decimal("0"), "bar_open_time"),
                    BarSlotAnchor(2, self.end, Decimal("1"), "bar_open_time"),
                ],
            )


if __name__ == "__main__":
    unittest.main()
