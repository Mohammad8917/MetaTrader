"""Read-only contract boundary for explicitly approved market observations.

Single responsibility:
    Define how application/domain services may request normalized,
    read-only market facts from a source that has been explicitly approved
    by the project's requirements and source-governance process.

Owns:
    - Source-neutral request and response contracts for market observations.
    - Instrument, timeframe, timestamp, price precision, and provenance
      metadata needed to validate returned facts.
    - Explicit unavailable, unsupported, stale, incomplete, and failed
      outcomes; this port must not imply that a source exists or is enabled.

Does not own:
    - Visual chart capture or image interpretation; those belong to the
      desktop/vision observation path.
    - Any MetaTrader Python API, MQL5 bridge, terminal memory/IPC access,
      undocumented protocol, or terminal-control mechanism.
    - Broker authentication, account operations, order placement,
      modification, cancellation, or execution.
    - Market analysis, signal generation, or trading recommendations.

Source restriction:
    A concrete adapter may be connected only after its source, permission,
    data semantics, licensing, freshness, and security have been approved.
    Until then, the capability is unavailable. The existence of this port
    does not authorize a non-visual MT5 data path or make such a path a
    project dependency.

Data contract:
    Prices must preserve instrument precision/tick-size semantics; numeric
    values must be finite; timestamps must be timezone-aware; timeframe
    and source identity must be explicit. Missing values are not synthesized.

Dependencies:
    This module may depend only on shared data contracts and neutral value
    types. It must not import any concrete feed, broker, MetaTrader, or
    storage implementation.

Acceptance criteria:
    The contract is read-only and provenance-aware; source approval is
    required before adapter binding; no terminal-control or order capability
    is expressible through this port.
"""
