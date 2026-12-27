"""Price/time scale semantics and validated scale parameters.

Single responsibility:
    Represent the mathematical scale applied to chart price and time axes,
    including supported modes, ranges, and units.

Owns:
    - Linear/logarithmic mode semantics where explicitly supported.
    - Price-axis bounds and optional, provenance-validated instrument precision/tick-size context; tick metadata is not required for continuous axis calibration.
    - Time-axis range, interval semantics, and timezone-aware boundaries.
    - Validation of scale parameters and unsupported modes.

Does not own:
    - OCR or reading scale labels from screenshots; Vision owns extraction.
    - Fitting calibration, transforming coordinates, or controlling zoom.
    - Forecasting, market analysis, terminal control, or persistence.

Inputs/outputs:
    Explicit axis bounds, units, mode, and instrument/time context in;
    immutable validated scale description or typed validation failure out.

Dependencies:
    Instrument constraints and neutral geometry/time value objects only.

Acceptance criteria:
    Invalid ranges, non-finite values, unsupported modes and missing price
    units are rejected. Missing tick metadata does not invalidate a
    continuous calibration; tick-dependent drawing policy is enforced by
    the owning drawing-tool family.
"""
