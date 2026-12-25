"""Domain definitions for chart drawing tools and their geometric semantics.

This package owns tool specifications, anchor semantics, geometric
constraints, and deterministic drawing-plan models. It does not interpret
markets, observe screenshots, interact with MT5, or persist chart state.

Each tool module is the sole owner of its own geometry and parameter
invariants. Shared primitives belong in specifications.py and constraints.py;
the catalog composes definitions but must not duplicate their rules.

Platform adapters map these neutral definitions to verified native UI
capabilities. No MT5 API, MQL5 bridge, order operation, or hidden terminal
control belongs in this package.
"""