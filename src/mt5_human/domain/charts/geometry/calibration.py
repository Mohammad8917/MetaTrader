"""Pure calibration solution and validity model for chart coordinate mapping.

Single responsibility:
    Represent and calculate a calibration solution from already-observed,
    validated anchor correspondences between screen and chart coordinates.

Owns:
    - Calibration parameters and the mapping assumptions they encode.
    - Deterministic fitting/solving from supplied anchor pairs where the
      selected transform model permits it.
    - Calibration identity/version and the chart-state context to which it
      applies.

Does not own:
    - Discovering anchors in screenshots, OCR, pixel sampling, or selecting
      calibration points from the UI.
    - Quality thresholds and confidence policy; calibration_quality.py owns
      those decisions.
    - Applying transforms to arbitrary coordinates; transform.py owns that.
    - Recalibration scheduling, zooming, scrolling, or clicking.

Inputs/outputs:
    Validated anchor correspondences, chart identity/state, and model
    parameters in; immutable calibration solution or explicit invalid/
    underdetermined result out.

Dependencies:
    Coordinate, scale, viewport, chart-state, and instrument value objects.
    No Vision, Application, GUI, OS, storage, or MetaTrader imports.

Acceptance criteria:
    Insufficient or inconsistent anchors cannot produce a valid solution;
    solution is tied to chart-state/calibration version; no image or UI I/O.
"""
