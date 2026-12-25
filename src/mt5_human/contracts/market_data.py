"""Boundary data schemas for normalized market observations.

Single responsibility:
    Define typed request/response and transport-neutral data shapes for
    quotes, candles, volume, timeframe identity, temporal metadata and
    market-data quality/freshness outcomes crossing an adapter boundary.

Owns:
    - Field names, types, units, identity and provenance required at the
      market-data boundary.
    - Explicit complete, partial, stale, unavailable, unsupported and failed
      response states.
    - Schema-level validation requirements and compatibility/version markers.

Does not own:
    - Canonical candle/quote invariants or temporal calculations; Domain
      market_data models own those semantics.
    - Broker source selection/approval, data acquisition or market analysis.
    - Database schemas, ORM entities, serialization implementation or
      terminal-specific data structures.

Dependencies:
    Neutral contract primitives and stable domain identifiers only. No
    concrete broker, MetaTrader, Vision, GUI or storage implementation.

Acceptance criteria:
    Units and timeframe are explicit; timestamps carry timezone/provenance;
    missing values remain explicit; mapping to Domain models is a separate
    validated boundary operation.
"""