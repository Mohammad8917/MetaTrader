"""Extracts the internal visual layout of an already detected chart region.

Sole responsibility:
    Identify candidate structural regions within a chart pane, such as
    price axis, time axis, plot viewport and visible subwindows, with
    confidence and source-frame coordinates.

Does not own:
    Detecting the outer chart pane, determining the plot viewport's final
    bounds, reading axis values, interpreting layout semantics, or mapping
    price/time values to screen coordinates.

Boundary:
    chart_region_detector owns the outer pane; chart_viewport_detector owns
    the plot viewport bounds; axis readers own axis labels/ticks. This
    module composes structural region observations without duplicating them.
"""