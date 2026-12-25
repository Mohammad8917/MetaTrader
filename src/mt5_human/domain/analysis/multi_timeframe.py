"""Domain composition rules for findings from multiple timeframes.

Single responsibility:
    Define the platform-neutral aggregate model and invariants for a set of
    independently produced findings across explicitly identified timeframes.

Owns:
    - The multi-timeframe analysis result structure and participating
      timeframe identities/roles.
    - Completeness, coverage and provenance requirements for the aggregate.
    - Domain rules that determine whether the aggregate is sufficiently
      complete to be evaluated by reconciliation policy.

Does not own:
    - Running per-timeframe analysis, fetching/capturing market data or
      orchestrating application workflows.
    - Temporal alignment of candles/windows; multi_timeframe_alignment.py
      owns that operation.
    - Agreement/conflict resolution or precedence; timeframe_reconciliation.py
      owns those policies.
    - Market-analysis algorithms that belong to their focused domain modules.

Dependencies:
    Domain analysis findings, timeframe value objects and neutral market
    state models only. No Intelligence orchestration, Application, adapters,
    external APIs or storage.

Acceptance criteria:
    Each finding retains timeframe identity, input-window provenance and
    confidence; missing or stale frames remain explicit; aggregation never
    implies agreement or invents absent evidence.
"""