"""Typed coordinate values with explicit chart, pixel, price and time spaces.

Sole responsibility:
    Define immutable coordinate/anchor values with explicit space, axis,
    origin and units; values from different spaces cannot be mixed implicitly.

Coordinate semantics:
    - Captured-image, captured-screen and chart-viewport-local pixels are
      distinct spaces.
    - CHART_SLOT is a continuous horizontal geometric coordinate used for
      the chart's displayed bar-slot positions.
    - BAR_INDEX is a discrete candle identity/index scoped to one validated
      ordered series and frame; it is not a continuous coordinate.
    - TIME is a timestamp/temporal value and is not interchangeable with
      CHART_SLOT or BAR_INDEX.
    - PRICE is an unrounded continuous axis estimate with an explicit unit
      and scale identity; it is not implicitly tick-aligned or an authoritative
      market-data quote. A tick-aligned drawing anchor is a separate semantic
      state and requires accepted instrument metadata and tool policy.

Owns:
    - Typed coordinate and anchor values, space/axis/origin/unit validation.
    - Rejection of non-finite, invalid-unit and mixed-space values.

Does not own:
    - Image-local-to-screen mapping (Vision coordinate_mapper.py).
    - Calibration fitting, scale interpretation, viewport discovery or
      forward/inverse transforms (their existing Domain geometry owners).
    - OCR, pixels, clicks, drags or terminal interaction.

Status:
    This file currently contains documentation only. GAP-GEO-01 remains
    IN REVIEW; no coordinate conversion or calibration is implemented here.
"""
