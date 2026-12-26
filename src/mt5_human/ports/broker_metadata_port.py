"""Application-facing Port for approved read-only broker/instrument metadata.

Sole responsibility:
    Declare the callable Protocol operations through which Application
    requests approved broker and instrument metadata.

Owns:
    - The narrow callable capability surface and adapter conformance rules.
    - Explicit unsupported, unavailable, stale and failed operation outcomes.

Does not own:
    - Request/result/status/error data schemas; canonical instrument data
      belongs to contracts/instruments.py or an already approved shared type.
    - Broker login, account data, positions, orders or execution.
    - MetaTrader Python API, MQL5 bridge, terminal memory or undocumented IPC.
    - Metadata-source approval policy, analysis, drawing or UI interaction.

Boundary:
    Protocol methods consume and return canonical Contract/Domain values
    and stable identifiers. Do not define request, response or metadata
    schema classes in this Port. A Port declaration does not approve a source.

Dependencies:
    Canonical neutral data types only. No broker SDK, MetaTrader package,
    concrete adapter or persistence implementation.

Acceptance criteria:
    Read-only capabilities are explicit and bounded; unknown facts remain
    unknown; no account or order operation is expressible here.
"""