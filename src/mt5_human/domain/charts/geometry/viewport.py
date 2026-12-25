"""Immutable model of the visible chart viewport and its axis ranges.

Single responsibility:
    Represent the currently visible chart region and its logical bounds,
    including visible price/time ranges and relevant scale context.

Owns:
    - Viewport bounds, visible price/time intervals, and dimensions expressed
      in explicit coordinate spaces.
    - Validation of non-empty ranges and internally consistent dimensions.
    - Viewport identity/version used to bind calibration and transforms.

Does not own:
    - Detecting viewport boundaries from screenshots; Vision owns detection.
    - Issuing zoom, scroll, pan, or resize commands.
    - Coordinate conversion algorithms or market analysis.

Inputs/outputs:
    Validated dimensions, ranges, and chart context in; immutable viewport
    value object or explicit validation failure out.

Dependencies:
    Coordinate, scale, and chart-state value objects only.

Acceptance criteria:
    Empty/inverted ranges and invalid dimensions are rejected; viewport
    changes are versionable; no UI action or image processing occurs.
"""
