"""Reserved boundary for shared platform-neutral safety and risk data schemas.

Scope:
    Define data schemas only if an actual cross-layer consumer requires
    shared safety/risk request or result values. The current file is a
    documentation placeholder; no concrete schema is implemented or approved.

Does not own:
    - Callable Protocols, I/O, authorization workflow or platform behavior.
    - The categorical manual-only invariant, owned by
      safety/manual_trading_policy.py.
    - Specialized risk/level calculations or validation algorithms, owned
      by their narrow safety Domain modules.
    - A duplicate representation of values that remain within one layer.

Gate:
    Implement a Contract only after identifying the concrete Application or
    adapter boundary, its independent consumer and the exact shared schema.
    Until then, use canonical Domain values and do not invent a generic
    safety Contract.

Acceptance criteria:
    Any future schema is platform-neutral, non-executable and non-duplicative;
    no order action or callable capability can be expressed here.
"""