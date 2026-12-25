"""Read-only Application port for explicitly approved market observations.

Single responsibility:
    Define how Application use cases request normalized, read-only market
    facts from a source explicitly approved by project requirements and
    source governance.

Owns:
    - Source-neutral request/response contracts for market observations.
    - Instrument, timeframe, timestamp, precision and provenance metadata
      needed to validate returned facts.
    - Explicit unavailable, unsupported, stale, incomplete and failed states.

Does not own:
    - Domain market-data models, temporal semantics or analysis algorithms.
    - Visual chart capture or image interpretation.
    - Any MetaTrader Python API, MQL5 bridge, terminal memory/IPC access,
      undocumented protocol or terminal-control mechanism.
    - Broker authentication, account operations, order placement,
      modification, cancellation or execution.
    - Market analysis, signal generation or trading recommendations.

Layer boundary:
    This is an outward-facing Application port. Domain models and policies
    must remain independent of this port and of data acquisition. Application
    validates returned contract data and maps it into Domain values before
    invoking Domain logic. Concrete adapters implement this port.

Source restriction:
    A concrete adapter may be connected only after its source, permission,
    data semantics, licensing, freshness and security have been approved.
    Until then, the capability is unavailable. The existence of this port
    does not authorize a non-visual MT5 data path or make such a path a
    project dependency.

Data correctness:
    Prices preserve instrument precision/tick-size semantics; numeric values
    are finite; timestamps are timezone-aware; timeframe and source identity
    are explicit. Missing values are never synthesized.

Dependencies:
    Application-owned neutral contracts and identifiers only. No concrete
    feed, broker, MetaTrader or storage implementation.

Acceptance criteria:
    The contract is read-only and provenance-aware; source approval precedes
    adapter binding; Domain remains I/O-independent; no terminal-control or
    order capability is expressible through this port.
"""