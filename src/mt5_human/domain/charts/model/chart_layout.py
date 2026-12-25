"""Logical model of chart regions and their spatial relationships.

Single responsibility:
    Represent the logical layout of a chart surface, including its price
    region, axes, toolbar, overlays, and auxiliary regions when observed.

Owns:
    - Region identities, roles, boundaries, and parent/adjacency relations.
    - Layout consistency rules and dimension validation.
    - A normalized layout representation independent of screenshot pixels.

Does not own:
    - Image recognition or detection of region boundaries; Vision owns that.
    - Pixel-to-chart calibration, clicking, toolbar navigation, or layout
      mutation.
    - Parsing market data or executing drawing tools.

Inputs/outputs:
    Normalized region descriptors and dimensions in; immutable validated
    layout model or explicit validation failure out.

Dependencies:
    Chart identity and coordinate/geometry value objects only.

Acceptance criteria:
    Invalid dimensions and overlapping/inconsistent region definitions are
    rejected according to explicit rules; no image or UI operation occurs.
"""
