"""Contract-shape tests for immutable visual-frame payloads and provenance."""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone

from mt5_human.contracts.visual_frame import (
    FrameCrop,
    ImageToScreenMapping,
    VisualFrame,
)


class VisualFrameContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.mapping = ImageToScreenMapping(
            1.0, 0.0, 0.0, 1.0, 100.0, 200.0, "top_left"
        )

    def make_frame(self, **overrides: object) -> VisualFrame:
        values: dict[str, object] = {
            "frame_id": "frame-001",
            "target_id": "target-chart-01",
            "captured_at": datetime(2026, 12, 27, 8, 0, tzinfo=timezone.utc),
            "monotonic_time_ns": 123_456,
            "monotonic_clock_id": "capture-clock-session-1",
            "width": 2,
            "height": 2,
            "pixel_format": "RGB8",
            "color_space": "sRGB",
            "row_stride": 6,
            "rotation_degrees": 0,
            "image_origin": "top_left",
            "image_to_screen": self.mapping,
            "pixels": bytes(range(12)),
        }
        values.update(overrides)
        return VisualFrame(**values)  # type: ignore[arg-type]

    def test_valid_frame_preserves_payload_and_capture_provenance(self) -> None:
        frame = self.make_frame(display_id="display-1")
        self.assertEqual(frame.frame_id, "frame-001")
        self.assertEqual(frame.target_id, "target-chart-01")
        self.assertEqual(frame.monotonic_clock_id, "capture-clock-session-1")
        self.assertEqual(frame.pixels, bytes(range(12)))

    def test_payload_requires_immutable_bytes_not_mutable_or_borrowed_buffers(self) -> None:
        with self.assertRaises(TypeError):
            self.make_frame(pixels=bytearray(12))
        with self.assertRaises(TypeError):
            self.make_frame(pixels=memoryview(bytes(12)))

    def test_producer_buffer_reuse_cannot_mutate_published_snapshot(self) -> None:
        producer_buffer = bytearray(range(12))
        immutable_snapshot = bytes(producer_buffer)
        frame = self.make_frame(pixels=immutable_snapshot)
        producer_buffer[:] = bytes([255] * 12)
        self.assertEqual(frame.pixels, bytes(range(12)))

    def test_payload_length_must_match_stride_and_height(self) -> None:
        with self.assertRaises(ValueError):
            self.make_frame(pixels=bytes(11))
        with self.assertRaises(ValueError):
            self.make_frame(pixels=bytes(13))

    def test_padded_rows_are_supported_when_payload_length_is_exact(self) -> None:
        frame = self.make_frame(row_stride=8, pixels=bytes(16))
        self.assertEqual(frame.row_stride, 8)
        self.assertEqual(len(frame.pixels), 16)

    def test_stride_must_hold_one_complete_encoded_row(self) -> None:
        with self.assertRaises(ValueError):
            self.make_frame(row_stride=5, pixels=bytes(10))

    def test_dimensions_and_integer_fields_reject_bool_and_invalid_values(self) -> None:
        with self.assertRaises(TypeError):
            self.make_frame(width=True)
        with self.assertRaises(ValueError):
            self.make_frame(height=0)
        with self.assertRaises(TypeError):
            self.make_frame(monotonic_time_ns=True)
        with self.assertRaises(ValueError):
            self.make_frame(monotonic_time_ns=-1)

    def test_capture_time_must_be_timezone_aware(self) -> None:
        with self.assertRaises(ValueError):
            self.make_frame(captured_at=datetime(2026, 12, 27, 8, 0))

    def test_frame_identity_and_clock_identity_are_required(self) -> None:
        with self.assertRaises(ValueError):
            self.make_frame(frame_id=" ")
        with self.assertRaises(ValueError):
            self.make_frame(target_id="")
        with self.assertRaises(ValueError):
            self.make_frame(monotonic_clock_id=" ")

    def test_pixel_format_and_color_space_must_agree(self) -> None:
        with self.assertRaises(ValueError):
            self.make_frame(pixel_format="GRAY8", color_space="sRGB", pixels=bytes(4), row_stride=2)
        with self.assertRaises(ValueError):
            self.make_frame(pixel_format="RGB8", color_space="GRAY")

    def test_crop_must_be_inside_source_frame(self) -> None:
        self.assertEqual(self.make_frame(crop=FrameCrop(0, 0, 2, 2)).crop.width, 2)
        with self.assertRaises(ValueError):
            self.make_frame(crop=FrameCrop(1, 1, 2, 2))
        with self.assertRaises(ValueError):
            FrameCrop(0, 0, 0, 1)

    def test_mapping_requires_finite_invertible_affine_coefficients(self) -> None:
        with self.assertRaises(ValueError):
            ImageToScreenMapping(1.0, 2.0, 2.0, 4.0, 0.0, 0.0, "top_left")
        with self.assertRaises(ValueError):
            ImageToScreenMapping(float("nan"), 0.0, 0.0, 1.0, 0.0, 0.0, "top_left")
        with self.assertRaises(ValueError):
            ImageToScreenMapping(1.0, 0.0, 0.0, 1.0, 0.0, 0.0, "center")  # type: ignore[arg-type]

    def test_rotation_and_origin_are_explicit_enumerated_values(self) -> None:
        self.assertEqual(self.make_frame(rotation_degrees=90).rotation_degrees, 90)
        with self.assertRaises(ValueError):
            self.make_frame(rotation_degrees=45)
        with self.assertRaises(ValueError):
            self.make_frame(rotation_degrees=True)
        with self.assertRaises(ValueError):
            self.make_frame(image_origin="center")

    def test_extreme_dimensions_fail_without_integer_overflow_or_allocation(self) -> None:
        with self.assertRaises(ValueError):
            self.make_frame(width=10**100, row_stride=3 * 10**100, pixels=b"")

    def test_affine_coefficients_reject_unrepresentably_large_integers(self) -> None:
        with self.assertRaises(ValueError):
            ImageToScreenMapping(10**1000, 0.0, 0.0, 1.0, 0.0, 0.0, "top_left")

    def test_frame_and_nested_values_are_immutable(self) -> None:
        frame = self.make_frame()
        with self.assertRaises(FrozenInstanceError):
            frame.frame_id = "changed"  # type: ignore[misc]
        with self.assertRaises(FrozenInstanceError):
            self.mapping.offset_x = 999.0  # type: ignore[misc]


if __name__ == "__main__":
    unittest.main()
