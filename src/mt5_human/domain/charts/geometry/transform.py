"""Pure transformations between explicitly typed chart coordinate spaces.

Single responsibility:
    Convert coordinates between screen, logical-chart, price, and time
    spaces using a valid calibration, scale, and viewport description.

Owns:
    - Forward and inverse coordinate transformations.
    - Preserving unrounded continuous values throughout forward/inverse
      geometric conversion.
    - Reporting out-of-range, non-invertible, stale, or unsupported
      transformation outcomes.

Quantization boundary:
    This module never selects a rounding mode, snaps prices to instrument
    ticks, or rounds screen coordinates. Tool-specific price tick alignment
    is owned by the relevant drawing-family module; screen-pixel conversion
    is an explicit visual-input boundary operation. The original unrounded
    estimate must remain available after any downstream quantization.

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
    rejected; no implicit mixing of price/time/pixel units occurs; transforms
    preserve unrounded values and perform no implicit quantization.
"""
