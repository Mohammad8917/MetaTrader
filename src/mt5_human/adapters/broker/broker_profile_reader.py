"""Normalize explicit, non-secret broker profile configuration.

Single responsibility:
    Translate a user-supplied broker profile into validated, source-labelled
    configuration metadata used to interpret instrument and session context.

May contain:
    - Non-secret broker display identity and region.
    - Explicit timezone and market-calendar identifiers/references.
    - Explicit symbol prefix, suffix and alias conventions.
    - Configuration version and provenance.

Must not contain or acquire:
    - Login credentials, passwords, tokens, account identifiers or balances.
    - Broker connectivity, authentication, session monitoring or order APIs.
    - Guessed timezone/calendar values or undocumented terminal data.
    - Instrument tick/precision facts owned by SymbolSpecification, or
      broker restrictions owned by BrokerConstraints.

Inputs/outputs:
    Validated user-supplied profile configuration in; normalized profile
    metadata with explicit missing/unknown fields and configuration
    provenance out.

Dependencies:
    Neutral profile/instrument/session contracts only. No broker SDK,
    MetaTrader API, network, OS, account or persistence connection.

Acceptance:
    Secret/account fields are rejected or excluded; all values are explicit;
    symbol naming rules are deterministic; no broker connection is possible.
"""