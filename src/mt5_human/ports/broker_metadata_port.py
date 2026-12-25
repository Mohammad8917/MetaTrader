"""Read-only contract boundary for approved broker and instrument metadata.

Single responsibility:
    Define access to static or slowly changing broker/instrument metadata
    required to interpret chart values safely, without exposing account
    control or trading capabilities.

Owns:
    - Neutral contracts for symbol identity, digits, tick size, point size,
      supported timeframe metadata, and other explicitly required
      instrument constraints.
    - Provenance, version/as-of information, and explicit unavailable or
      stale outcomes.
    - Distinguishing configured/user-supplied metadata from externally
      verified metadata.

Does not own:
    - Broker login/session management, account balances, positions, orders,
      execution, or transaction history.
    - MetaTrader Python API, MQL5 bridge, terminal memory access, or
      undocumented terminal IPC.
    - Market analysis, price prediction, chart drawing, or UI interaction.
    - The policy that decides whether a symbol or broker is permitted.

Source restriction:
    Accept metadata only from approved configuration, explicit user input,
    or a separately approved read-only source. An adapter must not use a
    hidden MT5 control/data channel. If required metadata cannot be verified,
    the caller must receive an explicit unknown/unavailable state.

Data correctness:
    Preserve exact decimal/tick semantics; do not silently infer digits,
    tick size, or price precision. Validate finite values and explicit units.

Dependencies:
    May depend on neutral instrument/broker metadata contracts only. Must
    not import broker SDKs, MetaTrader packages, concrete adapters, or
    persistence implementations.

Acceptance criteria:
    Metadata is read-only, source-labelled, and validated; unknown values
    remain unknown; no account or order operation is reachable.
"""
