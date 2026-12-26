"""Normalize approved broker-specific instrument restrictions.

Single responsibility:
    Translate explicit user-supplied or approved source rules into the
    neutral BrokerConstraints contract without acquiring broker sessions.

Owns:
    - Mapping source-labelled minimum/maximum/step and stop/freeze-distance
      restrictions, supported symbol flags and explicit session restrictions.
    - Preserving exact units, instrument identity, provenance and as-of data.
    - Returning unknown/unavailable when a rule is absent or ambiguous.

Does not own:
    - Intrinsic digits, point/tick size or contract semantics; those belong
      to SymbolSpecification and its metadata adapter.
    - Cross-model compatibility policy; Domain instrument_constraints.py
      owns invariants requiring both models.
    - Broker login, account data, order placement or order validation.
    - Broker SDKs, hidden MT5 APIs, MQL5 bridges, terminal memory or IPC.

Source gate:
    No concrete broker source is approved by this module's existence.
    Configured values must remain labelled as user-supplied, not verified.

Acceptance:
    Exact units and provenance are preserved; no missing rule is inferred;
    the adapter cannot connect to a broker or execute an order.
"""