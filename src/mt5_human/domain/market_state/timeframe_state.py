"""State model for one instrument's observations on one timeframe.

Single responsibility:
    Represent the current validated state and synchronization status of a
    single timeframe stream within a market snapshot.

Owns:
    - Timeframe identity, latest accepted interval/version and state status.
    - Freshness, continuity and synchronization facts supplied by validated
      observations.
    - Explicit states for current, stale, delayed, incomplete, gapped or
      unavailable timeframe data.

Does not own:
    - Timestamp/interval semantics, candle invariants or alignment algorithms.
    - Analysis findings, timeframe role assignment or conflict resolution.
    - Polling, subscriptions, scheduling, data acquisition or recovery workflow.

Dependencies:
    Domain temporal, candle and market-data quality value objects only.
    No adapters, Intelligence orchestration, Application or storage.

Acceptance criteria:
    State transitions are explicit; stale and missing data remain visible;
    one timeframe's state cannot silently overwrite another's; no wall-clock
    or external I/O occurs inside the model.
"""