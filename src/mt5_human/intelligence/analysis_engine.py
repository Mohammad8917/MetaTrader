"""Top-level coordinator for analysis of one accepted market snapshot.

Single responsibility:
    Coordinate the complete set of eligible domain analysis capabilities
    against one validated, provenance-linked market snapshot and assemble
    their findings into one reviewable analysis result.

Owns:
    - Selecting the analysis capabilities required by the accepted snapshot.
    - Invoking focused analysis coordinators and domain analysis services.
    - Aggregating findings while preserving source, timeframe, confidence,
      freshness and evidence references.
    - Reporting partial, insufficient and contradictory analysis explicitly.

Does not own:
    - Screenshot capture, OCR, chart observation acceptance or market-data
      acquisition.
    - Domain formulas, candle/time semantics, timeframe alignment or
      cross-timeframe conflict policy.
    - Application lifecycle, scheduling, retries, persistence or UI actions.
    - Trading decisions that execute automatically, or any order operation.

Relationship to timeframe_analyzer:
    This is the broad analysis coordinator for one accepted market snapshot.
    It delegates multi-timeframe work to timeframe_analyzer and must not
    duplicate per-timeframe analysis, alignment or reconciliation logic.

Dependencies:
    Focused Intelligence coordinators, Domain analysis capabilities and
    neutral analysis contracts only. No concrete GUI, OS, MetaTrader,
    broker or storage implementation.

Acceptance criteria:
    Every finding is traceable to accepted input evidence; partial and
    conflicting results remain explicit; analysis is deterministic where
    its inputs and policies permit; no trade is executed.
"""