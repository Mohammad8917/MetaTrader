"""Typed coordinate values and explicit coordinate-space semantics.

Single responsibility:
    Define immutable coordinate and anchor value objects for the distinct
    screen-pixel, logical-chart, price, and time coordinate spaces.

Owns:
    - Coordinate values with explicit space, axis, origin, and units.
    - Validation of finite pixel/logical values and valid price/time values.
    - Typed anchor correspondences without performing the transformation.

Does not own:
    - Coordinate conversion algorithms; transform.py owns those.
    - Calibration fitting, scale interpretation, or viewport discovery.
    - Reading pixels, OCR, clicking, dragging, or terminal interaction.

Inputs/outputs:
    Values are constructed from explicit numeric/time components and units.
    Invalid units, non-finite numbers, naive timestamps, or mixed coordinate
    spaces are rejected rather than silently coerced.

Dependencies:
    Neutral numeric/time types and chart-domain value objects only.

Acceptance criteria:
    Pixel, chart, price, and time values cannot be confused implicitly;
    units and axes are explicit; invalid values fail deterministically.
"""
