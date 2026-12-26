"""Application-facing Port for explicitly approved read-only market observations.

Sole responsibility:
    Declare callable Protocol operations through which Application requests
    normalized market facts from a separately approved source.

Owns:
    - The read-only callable capability surface and adapter conformance rules.
    - Source-approval gating and explicit unsupported/unavailable outcomes.

Does not own:
    - Market-data request/response/status schemas; contracts/market_data.py
      is their canonical data owner.
    - Domain market-data models, temporal semantics or analysis algorithms.
    - Visual chart capture or image interpretation.
    - Any MT5 Python API, MQL5 bridge, terminal memory/IPC or undocumented
      terminal-control mechanism.
    - Broker authentication, account operations or order execution.

Boundary:
    Methods consume and return canonical contracts/market_data.py values.
    Application validates returned data and maps it into Domain values.
    This Port's existence does not approve a source or authorize a non-visual
    MT5 data path; until source governance approves one, the capability is
    unavailable.

Dependencies:
    Neutral Contract/Domain values only; no concrete feed, broker,
    MetaTrader or storage implementation.

Acceptance criteria:
    No schema is redeclared here; provenance and freshness remain explicit;
    no terminal-control or trading capability is expressible.
"""