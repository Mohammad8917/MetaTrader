"""Behavioral tests for typed chart-coordinate values."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from decimal import Decimal

from mt5_human.domain.charts.geometry.coordinates import Coordinate


class PixelCoordinateTests(unittest.TestCase):
    def test_pixel_coordinate_preserves_subpixel_value_and_origin(self) -> None:
        point = Coordinate(12.5, "captured_image", "horizontal", "px", "top_left")
        self.assertEqual(point.value, 12.5)
        self.assertEqual(point.origin, "top_left")

    def test_pixel_coordinate_requires_explicit_origin(self) -> None:
        with self.assertRaisesRegex(ValueError, "origin"):
            Coordinate(12, "captured_screen", "vertical", "px")

    def test_pixel_coordinate_rejects_non_finite_value(self) -> None:
        with self.assertRaisesRegex(ValueError, "finite"):
            Coordinate(float("inf"), "viewport_local", "horizontal", "px", "top_left")

    def test_pixel_coordinate_rejects_wrong_unit(self) -> None:
        with self.assertRaisesRegex(ValueError, "unit"):
            Coordinate(12, "captured_image", "horizontal", "pixel", "top_left")


class ChartCoordinateTests(unittest.TestCase):
    def test_chart_slot_is_continuous_and_horizontal(self) -> None:
        point = Coordinate(4.25, "chart_slot", "horizontal", "bar-slot")
        self.assertEqual(point.value, 4.25)

    def test_chart_slot_rejects_vertical_axis(self) -> None:
        with self.assertRaisesRegex(ValueError, "horizontal"):
            Coordinate(4, "chart_slot", "vertical", "bar-slot")

    def test_bar_index_requires_series_and_frame_scope(self) -> None:
        point = Coordinate(
            7, "bar_index", "horizontal", "bar-index",
            series_id="EURUSD:M5", frame_id="frame-17",
        )
        self.assertEqual(point.series_id, "EURUSD:M5")

    def test_bar_index_rejects_boolean_and_negative_values(self) -> None:
        with self.assertRaises(TypeError):
            Coordinate(True, "bar_index", "horizontal", "bar-index",
                       series_id="series", frame_id="frame")
        with self.assertRaisesRegex(ValueError, "non-negative"):
            Coordinate(-1, "bar_index", "horizontal", "bar-index",
                       series_id="series", frame_id="frame")

    def test_time_requires_timezone_aware_datetime(self) -> None:
        with self.assertRaisesRegex(ValueError, "timezone-aware"):
            Coordinate(datetime(2026, 12, 27), "time", "horizontal", "datetime")
        point = Coordinate(
            datetime(2026, 12, 27, tzinfo=timezone.utc),
            "time", "horizontal", "datetime",
        )
        self.assertEqual(point.value.tzinfo, timezone.utc)

    def test_price_requires_decimal_vertical_axis_and_scale(self) -> None:
        point = Coordinate(
            Decimal("1.08425"), "price", "vertical", "EUR/USD",
            scale_id="price-scale-1",
        )
        self.assertEqual(point.value, Decimal("1.08425"))

    def test_price_does_not_infer_or_round_tick_precision(self) -> None:
        point = Coordinate(
            Decimal("1.084251"), "price", "vertical", "EUR/USD",
            scale_id="price-scale-1",
        )
        self.assertEqual(point.value, Decimal("1.084251"))

    def test_price_rejects_float_and_missing_scale(self) -> None:
        with self.assertRaises(TypeError):
            Coordinate(1.08425, "price", "vertical", "EUR/USD",
                       scale_id="price-scale-1")
        with self.assertRaisesRegex(ValueError, "scale_id"):
            Coordinate(Decimal("1.08425"), "price", "vertical", "EUR/USD")

    def test_price_rejects_non_finite_decimal(self) -> None:
        with self.assertRaisesRegex(ValueError, "finite"):
            Coordinate(Decimal("NaN"), "price", "vertical", "EUR/USD",
                       scale_id="price-scale-1")

    def test_metadata_cannot_be_attached_to_unrelated_coordinate_space(self) -> None:
        with self.assertRaisesRegex(ValueError, "scale_id"):
            Coordinate(2, "chart_slot", "horizontal", "bar-slot",
                       scale_id="unexpected")


if __name__ == "__main__":
    unittest.main()
