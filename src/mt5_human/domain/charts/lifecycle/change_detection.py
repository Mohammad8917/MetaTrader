"""Pure classification of chart-state changes and dependent-state invalidation.

Single responsibility:
    Compare two normalized chart-state snapshots and determine which
    derived chart facts are no longer valid because the chart context changed.

Owns:
    - Detecting semantic changes in symbol, timeframe, viewport, visible
      range, scale, chart dimensions, layout, or subwindow identity.
    - Returning the exact affected calibration, coordinate transform,
      viewport, or observation assumptions that must be invalidated.
    - Distinguishing unchanged, changed, and insufficiently comparable states.

Does not own:
    - Polling MT5, watching windows, capturing pixels, or detecting changes
      directly from screenshots.
    - Performing recalibration, refreshing observations, or mutating state.
    - Deciding whether a drawing should be changed or deleted.

Inputs/outputs:
    Inputs are immutable, normalized before/after chart-state values.
    Output is a deterministic change classification and invalidation set;
    insufficient evidence is reported as unknown, not unchanged.

Dependencies:
    Chart-domain state and geometry value objects only. No Application,
    Vision, OS, storage, broker, or MetaTrader SDK imports.

Acceptance criteria:
    Symbol, timeframe, viewport, scale, dimensions, or layout changes
    invalidate every dependent transform; irrelevant changes do not cause
    unrelated invalidation; equal inputs always produce equal results.
"""
