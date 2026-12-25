"""Pure calibration quality, uncertainty, and acceptance-threshold policy.

Single responsibility:
    Evaluate the quality of an existing calibration solution using explicit
    residual, confidence, coverage, and uncertainty measurements.

Owns:
    - Representing calibration residuals, confidence, uncertainty, and
      sample/anchor coverage.
    - Applying explicit acceptance thresholds and classifying calibration
      as acceptable, degraded, invalid, or indeterminate.
    - Returning measurable reasons for rejection or degradation.

Does not own:
    - Extracting anchors or observations from images.
    - Solving calibration parameters; calibration.py owns that.
    - Relaxing thresholds silently, controlling display, clicking, or
      triggering recalibration.

Inputs/outputs:
    Inputs are a calibration solution, measured residual/coverage values,
    and explicit threshold policy. Output is a deterministic quality result.

Dependencies:
    Calibration and geometry value objects only; no Vision, Application,
    platform, storage, or MetaTrader imports.

Acceptance criteria:
    Out-of-bound calibration is never valid; missing measurements are
    indeterminate rather than assumed acceptable; thresholds are explicit
    and versionable.
"""
