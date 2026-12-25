"""Pure domain policy for the freshness of market observations.

Single responsibility:
    Evaluate whether timestamped market observations satisfy explicit
    freshness limits at a caller-supplied reference instant.

Owns:
    - Freshness thresholds and age classification for quotes, candles and
      other timestamped observations.
    - Deterministic stale/current/expired/unknown classification from
      validated temporal metadata and explicit policy inputs.
    - Distinguishing unavailable freshness evidence from a confirmed stale
      observation.

Does not own:
    - Clock access, polling, timers, scheduling, retries or data acquisition.
    - Per-timeframe stream state, continuity or synchronization transitions;
      market_state/timeframe_state.py owns those state facts.
    - Timestamp and interval semantics; market_data/temporal.py owns them.
    - Market-session calendars, exchange holidays or session schedules.
    - Application readiness/recovery workflows or persistence.

Dependencies:
    Canonical temporal values and neutral market-data quality models only.
    No OS, broker, MetaTrader, Vision, Application, network or storage.

Acceptance criteria:
    The reference instant and policy thresholds are explicit; identical
    inputs produce identical classifications; missing timestamps or
    uncertain provenance never become a positive freshness assertion.
"""
