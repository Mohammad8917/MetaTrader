"""Coordinates independent analysis across an accepted set of timeframes.

Single responsibility:
    Compose focused domain analysis capabilities for each eligible
    timeframe, then pass their findings through domain aggregation,
    alignment and reconciliation policies.

Owns:
    - Selecting the already-provided timeframe observations eligible for
      analysis according to explicit input policy.
    - Invoking independent per-timeframe analysis capabilities.
    - Collecting findings with timeframe identity, provenance and confidence.
    - Delegating alignment and conflict classification to their canonical
      Domain owners and returning a reviewable multi-timeframe result.

Does not own:
    - Capturing screenshots, reading chart axes, acquiring broker data or
      fetching candles.
    - Defining temporal semantics, candle models, market-analysis formulas,
      alignment algorithms or conflict/precedence policy.
    - Application lifecycle, scheduling, retries, persistence or user input.
    - Producing trading orders or executing trades.

Relationship to analysis_engine:
    analysis_engine is the top-level coordinator for the complete analysis
    of one accepted market snapshot. It delegates multi-timeframe work here;
    this module must not become a competing general analysis engine.

Dependencies:
    Focused Domain analysis services/models and explicit analysis contracts.
    No concrete adapters, GUI, MetaTrader SDK, broker SDK or storage.

Acceptance criteria:
    Each timeframe is analyzed independently from its own validated inputs;
    unavailable/stale frames are reported, not fabricated; all cross-frame
    conclusions retain provenance and unresolved conflicts.
"""