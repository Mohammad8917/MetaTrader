"""Extracts structural regions inside an already detected chart pane.

Sole responsibility:
    Identify candidate non-plot structural regions, such as price axis,
    time axis, toolbar and visible subwindows, with confidence and
    source-frame coordinates.

Does not own:
    Detecting the outer chart pane, detecting the plot viewport, reading
    axis values, interpreting layout semantics, or mapping price/time
    values to screen coordinates.

Boundary:
    chart_region_detector owns the outer pane.
    chart_viewport_detector exclusively owns plot viewport bounds.
    Axis readers own their respective labels and ticks.
    This module must not emit a competing plot-viewport geometry result.
"""