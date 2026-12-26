"""Executable acceptance tests for canonical temporal semantics."""

from __future__ import annotations

import ast
import inspect
import unittest
from datetime import datetime, timedelta, timezone, tzinfo
from zoneinfo import ZoneInfo

from mt5_human.domain.market_data import temporal


class UnverifiedTimezone(tzinfo):
    """A custom timezone whose transition semantics are not accepted."""

    def utcoffset(self, dt: datetime | None) -> timedelta:
        return timedelta(0)

    def dst(self, dt: datetime | None) -> timedelta:
        return timedelta(0)


class TemporalSemanticsTests(unittest.TestCase):
    def test_equivalent_offsets_normalize_to_the_same_instant(self) -> None:
        plus_two = datetime(
            2026, 5, 1, 14, 30, tzinfo=timezone(timedelta(hours=2))
        )
        utc_value = datetime(2026, 5, 1, 12, 30, tzinfo=timezone.utc)

        self.assertEqual(
            temporal.normalize_instant(plus_two),
            temporal.normalize_instant(utc_value),
        )
        self.assertEqual(plus_two.utcoffset(), timedelta(hours=2))

    def test_naive_datetime_is_rejected(self) -> None:
        with self.assertRaises(temporal.NaiveDateTimeError):
            temporal.normalize_instant(datetime(2026, 5, 1, 12, 30))

    def test_unverified_custom_timezone_is_rejected(self) -> None:
        value = datetime(2026, 5, 1, 12, 30, tzinfo=UnverifiedTimezone())
        with self.assertRaises(temporal.UnsupportedTimezoneError):
            temporal.normalize_instant(value)

    def test_ambiguous_zoneinfo_time_requires_explicit_fold(self) -> None:
        zone = ZoneInfo("America/New_York")
        ambiguous = datetime(2024, 11, 3, 1, 30, tzinfo=zone)

        with self.assertRaises(temporal.AmbiguousLocalTimeError):
            temporal.normalize_instant(ambiguous)

        first = temporal.normalize_instant(ambiguous, ambiguous_fold=0)
        second_value = ambiguous.replace(fold=1)
        second = temporal.normalize_instant(second_value, ambiguous_fold=1)

        self.assertEqual(second - first, timedelta(hours=1))

    def test_nonexistent_zoneinfo_time_is_rejected(self) -> None:
        nonexistent = datetime(
            2024, 3, 10, 2, 30, tzinfo=ZoneInfo("America/New_York")
        )
        with self.assertRaises(temporal.NonexistentLocalTimeError):
            temporal.normalize_instant(nonexistent)

    def test_unambiguous_zoneinfo_time_needs_no_fold_override(self) -> None:
        value = datetime(
            2024, 11, 3, 3, 30, tzinfo=ZoneInfo("America/New_York")
        )
        self.assertEqual(
            temporal.normalize_instant(value).tzinfo, timezone.utc
        )

    def test_inconsistent_fold_metadata_is_rejected(self) -> None:
        value = datetime(
            2024, 11, 3, 3, 30, tzinfo=ZoneInfo("America/New_York")
        )
        with self.assertRaises(temporal.InvalidFoldError):
            temporal.normalize_instant(value, ambiguous_fold=0)

    def test_interval_rejects_empty_and_reversed_ranges(self) -> None:
        start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        same = start
        earlier = start - timedelta(seconds=1)

        with self.assertRaises(temporal.InvalidIntervalError):
            temporal.TemporalInterval(start, same)
        with self.assertRaises(temporal.InvalidIntervalError):
            temporal.TemporalInterval(start, earlier)

    def test_interval_is_half_open_at_adjacent_boundary(self) -> None:
        start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        middle = start + timedelta(hours=1)
        end = middle + timedelta(hours=1)
        left = temporal.TemporalInterval(start, middle)
        right = temporal.TemporalInterval(middle, end)

        self.assertFalse(temporal.intervals_overlap(left, right))
        self.assertFalse(temporal.intervals_overlap(right, left))

    def test_interval_overlap_is_symmetric(self) -> None:
        start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        left = temporal.TemporalInterval(
            start, start + timedelta(hours=2)
        )
        right = temporal.TemporalInterval(
            start + timedelta(hours=1), start + timedelta(hours=3)
        )

        self.assertTrue(temporal.intervals_overlap(left, right))
        self.assertTrue(temporal.intervals_overlap(right, left))

    def test_interval_touching_at_end_does_not_overlap(self) -> None:
        start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        first = temporal.TemporalInterval(
            start, start + timedelta(minutes=5)
        )
        second = temporal.TemporalInterval(
            start + timedelta(minutes=5), start + timedelta(minutes=10)
        )
        self.assertFalse(temporal.intervals_overlap(first, second))

    def test_event_observation_and_ingestion_times_remain_distinct(self) -> None:
        event = datetime(2026, 1, 1, 10, tzinfo=timezone.utc)
        observed = datetime(2026, 1, 1, 10, 1, tzinfo=timezone.utc)
        ingested = datetime(2026, 1, 1, 10, 2, tzinfo=timezone.utc)
        provenance = temporal.TemporalProvenance(
            event_time=event,
            observation_time=observed,
            ingestion_time=ingested,
        )

        self.assertEqual(provenance.event_time, event)
        self.assertEqual(provenance.observation_time, observed)
        self.assertEqual(provenance.ingestion_time, ingested)
        self.assertEqual(
            provenance.ingestion_time - provenance.event_time,
            timedelta(minutes=2),
        )

    def test_fold_metadata_without_timestamp_is_rejected(self) -> None:
        with self.assertRaises(temporal.InvalidFoldError):
            temporal.TemporalProvenance(event_ambiguous_fold=0)

    def test_age_is_deterministic_from_caller_supplied_reference(self) -> None:
        observed = datetime(2026, 1, 1, 10, tzinfo=timezone.utc)
        reference = datetime(2026, 1, 1, 10, 3, tzinfo=timezone.utc)

        self.assertEqual(
            temporal.age_at(reference, observed), timedelta(minutes=3)
        )
        self.assertEqual(
            temporal.age_at(observed, reference), -timedelta(minutes=3)
        )

    def test_interval_overlap_properties_over_small_ordered_domain(self) -> None:
        origin = datetime(2026, 1, 1, tzinfo=timezone.utc)
        intervals = [
            temporal.TemporalInterval(
                origin + timedelta(minutes=start),
                origin + timedelta(minutes=end),
            )
            for start in range(4)
            for end in range(start + 1, 5)
        ]

        for left in intervals:
            for right in intervals:
                self.assertEqual(
                    temporal.intervals_overlap(left, right),
                    temporal.intervals_overlap(right, left),
                )

    def test_domain_temporal_module_has_no_clock_or_io_calls(self) -> None:
        tree = ast.parse(inspect.getsource(temporal))
        forbidden_imports = {
            "os",
            "pathlib",
            "socket",
            "subprocess",
            "time",
            "urllib",
            "requests",
        }
        forbidden_calls = {"now", "utcnow", "time", "monotonic", "sleep"}

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    self.assertNotIn(alias.name.split(".")[0], forbidden_imports)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    self.assertNotIn(node.module.split(".")[0], forbidden_imports)
            elif isinstance(node, ast.Call):
                if isinstance(node.func, ast.Attribute):
                    self.assertNotIn(node.func.attr, forbidden_calls)
                elif isinstance(node.func, ast.Name):
                    self.assertNotIn(node.func.id, forbidden_calls)


if __name__ == "__main__":
    unittest.main()
