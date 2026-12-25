"""Pure transformations between explicitly typed chart coordinate spaces.

Single responsibility:
    Convert coordinates between screen, logical-chart, price, and time
    spaces using a valid calibration, scale, and viewport description.

Owns:
    - Forward and inverse coordinate transformations.
    - Explicit rounding/quantization at the boundary where instrument
      tick-size or screen-pixel precision requires it.
    - Reporting out-of-range, non-invertible, stale, or unsupported
      transformation outcomes.

Does not own:
    - Discovering calibration observations, reading screenshots, or
      recalibrating.
    - Capturing pixels, clicking, zooming, scrolling, or desktop state.
    - Choosing drawing geometry or interpreting market structure.

Inputs/outputs:
    Typed coordinate, calibration, scale, viewport, and freshness context
    in; typed transformed coordinate or explicit failure out.

Dependencies:
    Coordinates, calibration, scale, viewport, and instrument value objects.
    No Vision, Application, OS, storage, or MetaTrader dependencies.

Acceptance criteria:
    Round-trip error is bounded and reported; stale/invalid calibration is
    rejected; no implicit mixing of price/time/pixel units occurs.
"""
