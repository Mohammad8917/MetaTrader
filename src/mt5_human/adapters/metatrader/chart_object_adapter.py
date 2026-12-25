"""Translates chart-object boundary data for the visual MT5 adapter.

Sole responsibility:
    Convert between platform-neutral chart-object observation/intent
    contracts and the MetaTrader visual-adapter representation required by
    the approved interaction boundary.

Owns:
    - Explicit field/identifier mapping and preservation of provenance,
      uncertainty and unsupported states.
    - Mapping supported chart-object categories to neutral adapter metadata.

Does not own:
    - Detecting objects in screenshots, reading terminal internals, or
      accessing MT5 object APIs/MQL5 bridges.
    - Drawing geometry, tool capability discovery, toolbar selection,
      mouse/keyboard dispatch, matching or semantic verification.
    - Deciding whether an object may be modified or deleted.

Boundary:
    Vision detects visual candidates; Domain validates and interprets
    normalized object data; Application owns lifecycle decisions;
    analytical_tool_adapter owns tool-capability mapping. This adapter
    performs translation only and must not become a second object reader.
"""