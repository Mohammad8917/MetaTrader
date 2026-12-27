"""Contract-shape tests for market observation provenance schemas."""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from mt5_human.contracts.market_data import (
    InputSeriesReference,
    MarketDataResult,
    MarketObservationProvenance,
    MarketTemporalProvenance,
    ProvenanceFieldStatus,
    SourceRecordReference,
    TimestampProvenance,
)


class MarketDataContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.event = TimestampProvenance(
            datetime(2026, 6, 1, 10, 0, tzinfo=timezone.utc),
            "exchange-clock-v2",
            "Etc/UTC",
            "2026a",
            0,
        )
        self.observed = TimestampProvenance(
            datetime(2026, 6, 1, 10, 0, 1, tzinfo=timezone.utc),
            "capture-clock-v1",
            "Etc/UTC",
            "2026a",
            0,
        )
        self.ingested = TimestampProvenance(
            datetime(2026, 6, 1, 10, 0, 2, tzinfo=timezone.utc),
            "application-clock-v1",
            "Etc/UTC",
            "2026a",
            0,
        )
        self.series = InputSeriesReference(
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
        self.record = SourceRecordReference(
            "visual-source", "r1", "frame-record-42", "r7"
        )

    def test_timestamp_contract_preserves_explicit_ambiguous_fold(self) -> None:
        repeated_local_time = datetime(
            2026, 10, 25, 2, 30, tzinfo=ZoneInfo("Europe/Berlin"), fold=1
        )
        timestamp = TimestampProvenance(
            repeated_local_time, "exchange-clock-v2", "Europe/Berlin", "2026a",
            3600, 1,
        )
        self.assertEqual(timestamp.ambiguous_fold, 1)
        self.assertEqual(timestamp.value.fold, 1)

    def test_source_record_and_series_revisions_are_explicit(self) -> None:
        self.assertEqual(self.record.record_revision, "r7")
        self.assertEqual(self.series.series_revision, "r3")
        self.assertEqual(self.series.timeframe_revision, "r1")

    def test_clock_roles_and_timezone_provenance_remain_distinct(self) -> None:
        temporal = MarketTemporalProvenance(
            self.event, self.observed, self.ingested, None
        )
        self.assertNotEqual(
            temporal.event_time.source_clock_id,
            temporal.observation_time.source_clock_id,
        )
        self.assertNotEqual(
            temporal.observation_time.source_clock_id,
            temporal.ingestion_time.source_clock_id,
        )
        self.assertEqual(
            temporal.event_time.source_timezone_database_version, "2026a"
        )

    def test_missing_source_clock_facts_are_representable_without_guessing(self) -> None:
        timestamp = TimestampProvenance(
            datetime(2026, 6, 1, 10, tzinfo=timezone.utc),
            None,
            None,
            None,
            None,
        )
        self.assertIsNone(timestamp.source_clock_id)
        self.assertIsNone(timestamp.source_timezone_id)
        self.assertIsNone(timestamp.source_utc_offset_seconds)

    def test_observation_preserves_all_source_and_series_references(self) -> None:
        observation = MarketObservationProvenance(
            "observation-1",
            "r4",
            "instrument-eurusd",
            "r2",
            "timeframe-m1",
            "r1",
            self.series,
            (self.record,),
            MarketTemporalProvenance(self.event, self.observed, self.ingested, None),
            "complete",
            (ProvenanceFieldStatus("event_time", "present", None),),
            (),
        )
        self.assertEqual(observation.observation_revision, "r4")
        self.assertEqual(observation.source_records, (self.record,))
        self.assertEqual(observation.input_series, self.series)

    def test_partial_provenance_keeps_missing_reason_codes(self) -> None:
        observation = MarketObservationProvenance(
            "observation-2",
            "r1",
            "instrument-eurusd",
            "r2",
            "timeframe-m1",
            "r1",
            self.series,
            (),
            MarketTemporalProvenance(None, self.observed, self.ingested, None),
            "partial",
            (
                ProvenanceFieldStatus("event_time", "absent", "EVENT_TIME_UNAVAILABLE"),
                ProvenanceFieldStatus("source_clock_id", "unknown", None),
                ProvenanceFieldStatus("source_timezone_id", "redacted", "PRIVACY_POLICY"),
                ProvenanceFieldStatus("timezone_database", "not_applicable", None),
            ),
            ("EVENT_TIME_UNAVAILABLE",),
        )
        self.assertEqual(observation.completeness, "partial")
        self.assertEqual(
            {item.state for item in observation.field_states},
            {"absent", "unknown", "redacted", "not_applicable"},
        )
        self.assertEqual(observation.missing_reason_codes, ("EVENT_TIME_UNAVAILABLE",))

    def test_result_states_do_not_require_fabricated_observations(self) -> None:
        result = MarketDataResult("unavailable", None, ("SOURCE_UNAVAILABLE",))
        self.assertIsNone(result.observation)
        self.assertEqual(result.status, "unavailable")

    def test_mutable_source_record_container_is_rejected(self) -> None:
        with self.assertRaises(TypeError):
            MarketObservationProvenance(
                "observation-3", "r1", "instrument-eurusd", "r2",
                "timeframe-m1", "r1", self.series, [self.record],  # type: ignore[arg-type]
                MarketTemporalProvenance(self.event, self.observed, self.ingested, None),
                "complete", (), ()
            )

    def test_contract_values_are_frozen(self) -> None:
        with self.assertRaises(FrozenInstanceError):
            self.record.record_id = "mutated"  # type: ignore[misc]


if __name__ == "__main__":
    unittest.main()
