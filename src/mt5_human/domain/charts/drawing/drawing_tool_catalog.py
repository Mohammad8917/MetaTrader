"""Canonical composition and lookup catalog for domain drawing-tool definitions.

Single responsibility:
    Assemble the supported domain drawing specifications into one validated,
    immutable catalog and provide lookup by stable domain tool identifier.

Owns:
    - Registering each canonical tool specification exactly once.
    - Detecting duplicate identifiers, missing definitions, and inconsistent
      cross-family metadata.
    - Read-only lookup and enumeration of domain-supported tool definitions.
    - Distinguishing domain-defined tools from platform-verified capabilities.

Does not own:
    - Reimplementing tool geometry, anchor rules, or parameter validation.
    - Claiming every catalog entry is available in every MT5 build, broker,
      display mode, or platform.
    - Detecting/selecting toolbar controls, dispatching input, or drawing.
    - Mapping vendor-specific MT5 constants; platform adapters own that map.

Boundary:
    Catalog membership means only that the domain understands the tool.
    Runtime support requires explicit adapter capability evidence and
    verification against the actual terminal/build/platform.

Dependencies:
    Canonical specifications and family modules only. No UI, Vision,
    Application, storage, broker, or MetaTrader SDK imports.

Acceptance criteria:
    Identifiers are unique; catalog output is immutable and deterministic;
    unsupported runtime capability remains unavailable; no side effects.
"""