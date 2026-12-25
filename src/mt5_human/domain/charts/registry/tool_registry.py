"""Consolidation candidate; no independent tool-catalog responsibility.

The canonical domain catalog and lookup owner is
domain/charts/drawing/drawing_tool_catalog.py. Tool schema ownership remains
in domain/charts/drawing/specifications.py. This file must not create a
second registry, duplicate tool IDs, or maintain a competing capability list.

Before removal or repurposing, inspect imports, tests and external references.
If a distinct registry behavior is demonstrated, define that behavior
narrowly and make it consume the canonical drawing catalog rather than
redeclaring specifications or platform capabilities.
"""