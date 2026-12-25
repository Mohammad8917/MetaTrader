"""Canonical domain drawing-tool specifications and anchor contracts.

Project: MetaTrader; version: 0.1.0; Python: 3.13–3.15 plus later verified stable releases; author: mohamad hasanzadeh; repository: https://github.com/Mohammad8917/MetaTrader.

Single responsibility:
    Define the canonical, platform-neutral schema for a drawing tool:
    stable domain identifier, tool family, anchor roles/cardinality,
    required parameters, and semantic properties.

Owns:
    - Canonical tool-kind identifiers and immutable specification structures.
    - Required/optional anchor roles, order, count, and coordinate-space
      requirements.
    - Parameter schema references, capability declarations, and versioning
      metadata for domain definitions.
    - Cross-tool invariants common to every drawing specification.

Does not own:
    - Family-specific geometric algorithms; dedicated modules own those.
    - Catalog registration/lookup (drawing_tool_catalog.py owns composition).
    - Toolbar selection, native MT5 enum mapping, UI execution, screenshot
      verification, persistence, or market signal generation.

Dependencies:
    Domain geometry and drawing primitives only. No adapters, Vision,
    Application, storage, or MetaTrader SDK imports.

Acceptance criteria:
    Every supported domain tool has exactly one canonical specification;
    anchor semantics are explicit; platform capability is not inferred from
    the existence of a specification; no executable side effect exists.
"""