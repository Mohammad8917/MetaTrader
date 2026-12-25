"""Canonical temporal value semantics for market observations.

Single responsibility:
    Define platform-neutral rules for timestamps, timezone awareness,
    temporal ordering, timeframe intervals, candle boundaries and age
    calculations used by market-data and analysis domains.

Owns:
    - Explicit timezone-aware instant and interval semantics.
    - Validation of temporal ordering and interval boundaries.
    - Deterministic market-data age calculations when the reference instant
      is supplied by the caller.
    - Distinguishing event time, observation time and ingestion time.

Does not own:
    - System clock access, scheduling, timers, waiting, retries or deadlines.
    - Broker/market session calendars or holiday data.
    - Candle OHLCV invariants, market analysis, timeframe alignment or
      cross-timeframe conflict policy.
    - Persistence format or UTC storage implementation.

Dependencies:
    Neutral standard-library temporal types and domain value objects only.
    No OS, broker, MetaTrader, network, Application or storage dependency.

Acceptance criteria:
    Naive timestamps are rejected where an instant is required; timezone
    conversion is explicit; ordering and age calculations are deterministic;
    daylight-saving ambiguity is never silently guessed.
"""