"""Adapt approved read-only instrument specification metadata.

Single responsibility:
    Normalize explicit user-supplied or separately approved external
    instrument facts into the neutral SymbolSpecification contract.

Owns:
    - Mapping source fields to canonical instrument identity, digits,
      point/tick size and value, contract units and declared precision.
    - Preserving source identity, as-of/version, units and unavailable or
      stale outcomes.
    - Rejecting non-finite, contradictory or unit-ambiguous values.

Does not own:
    - MetaTrader UI observation; symbol_metadata_reader.py owns visible
      terminal symbol-specification evidence.
    - Broker-specific limits; symbol_rules_reader.py maps BrokerConstraints.
    - Broker authentication, account data, trading or order operations.
    - Hidden MT5 APIs, MQL5 bridges, terminal memory or undocumented IPC.

Source gate:
    No concrete source is approved by this module's existence. Bind only
    after source permission, licensing, provenance, freshness, semantics
    and security review. User-supplied values remain labelled as configured,
    not externally verified.

Dependencies:
    Neutral instrument contracts and validation primitives only; no broker
    SDK, MetaTrader package, network client or storage implementation.

Acceptance:
    Exact decimal/tick semantics and provenance are preserved; unknown facts
    remain unknown; no account or order capability is expressible.
"""