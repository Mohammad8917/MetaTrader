"""Pure temporal alignment of observations across timeframe windows.

Single responsibility:
    Determine which candle and analysis windows from different timeframes
    refer to comparable market intervals for one instrument and reference
    instant.

Owns:
    - Mapping timeframe intervals to explicit common comparison windows.
    - Detecting gaps, partial overlaps, stale windows and incomplete bars.
    - Returning alignment status and the exact source-window references.

Does not own:
    - OHLCV candle validation or timestamp/timezone primitives.
    - Per-timeframe market analysis, trend interpretation or signal scoring.
    - Cross-timeframe agreement/conflict resolution or timeframe precedence.
    - Data acquisition, resampling side effects, scheduling or persistence.

Dependencies:
    Canonical candle and temporal domain models only. No Vision, broker,
    MetaTrader, Application, Intelligence or storage implementation.

Acceptance criteria:
    Alignment is deterministic for the same inputs and reference instant;
    incomplete or non-comparable windows are explicit; no future or stale
    observation is silently treated as current.
"""