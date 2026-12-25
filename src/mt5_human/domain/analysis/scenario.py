"""Composes reviewable market scenarios from existing analysis findings.

Single responsibility:
    Assemble a scenario from independently produced findings, candidate
    entry/exit levels, trigger conditions, and explicit invalidation criteria.

Owns:
    - Scenario identity, thesis and referenced evidence.
    - Preconditions, trigger conditions, invalidation and expiry semantics.
    - Association of candidate levels produced by entry_exit_levels.py.
    - Explicit incomplete, conflicting and unresolved scenario states.

Does not own:
    - Calculating entry/exit price levels or risk/reward values.
    - Producing trend, structure, momentum, liquidity or pattern findings.
    - Resolving conflicting findings or manufacturing confluence.
    - Risk authorization, user approval, broker access or order execution.

Dependencies:
    May consume typed Domain analysis findings and candidate-level values.
    Must not acquire market data, inspect screenshots, access platform APIs,
    persist records or import concrete adapters.

Acceptance criteria:
    Every scenario claim references its source findings; levels are linked
    rather than recalculated; invalidation is explicit; missing or conflicting
    evidence remains visible; no order or automated execution is possible.
"""
