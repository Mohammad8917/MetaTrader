"""Canonical domain model and invariants for one market candle/bar.

Single responsibility:
    Represent one instrument/timeframe OHLCV observation over an explicit
    half-open or otherwise formally specified time interval.

Owns:
    - Open, high, low, close and optional volume values with explicit units.
    - Instrument identity, timeframe, interval boundaries and provenance.
    - Invariants such as finite prices, valid OHLC ordering, non-negative
      volume and consistency with supplied instrument precision.
    - Explicit distinction between complete, partial and synthetic bars.

Does not own:
    - Reading candles from a broker or terminal, OCR, chart pixel detection,
      aggregation of raw ticks, freshness policy or persistence.
    - Trend, pattern, support/resistance or multi-timeframe interpretation.
    - Timezone conversion rules or market calendar/session definitions;
      temporal.py and the market-session owner provide those semantics.

Dependencies:
    Neutral instrument, temporal and numeric domain value objects only.
    No adapter, GUI, broker SDK, MetaTrader API or storage dependency.

Acceptance criteria:
    Invalid OHLC relationships, non-finite values and ambiguous time
    intervals are rejected; precision and provenance are preserved; no
    missing price or volume is silently fabricated.
"""