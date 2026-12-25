"""Neutral taxonomy of primitive chart graphical-object specifications.

Single responsibility:
    Define the domain-level categories and shared metadata contract for
    primitive graphical annotations, independent of MT5 implementation types.

Owns:
    - Stable domain categories for lines, levels, shapes, text, markers,
      regions, and other explicitly supported primitives.
    - Shared identity, anchor-role, and capability-description fields that
      are genuinely common to primitive objects.
    - Validation that primitive categories have consistent metadata.

Does not own:
    - Tool-family geometry; dedicated modules own their exact constructions.
    - Vendor-specific MT5 object enum names, native handles, or API mappings.
    - Toolbar discovery, drawing execution, rendering, market analysis,
      persistence, or order operations.

Boundary:
    This is a domain taxonomy, not a duplicate tool catalog. The catalog
    composes canonical specifications; family modules define geometry;
    adapters map domain identifiers to verified native UI operations.

Dependencies:
    Canonical drawing specifications and neutral identity/value objects only.

Acceptance criteria:
    Categories are stable and vendor-neutral; family-specific rules are not
    duplicated; an object category never implies runtime platform support.
"""