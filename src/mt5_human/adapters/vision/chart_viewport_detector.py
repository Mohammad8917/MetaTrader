"""Locates the drawable plot viewport inside a detected chart pane.

Sole responsibility:
    Identify the pixel bounds of the chart's plotting surface, excluding
    surrounding axes, toolbar, tabs and other non-plot regions.

Does not own:
    Outer chart-pane detection, full internal layout segmentation, axis
    label extraction, price/time calibration, or drawing execution.

Boundary:
    Consumes a chart-region candidate and layout evidence; returns a
    viewport candidate in the same coordinate frame with confidence.
"""