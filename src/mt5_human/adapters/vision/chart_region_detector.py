"""Locates the outer bounds of chart panes in a captured screen image.

Sole responsibility:
    Return candidate rectangles for chart panes and their confidence,
    coordinate-frame identity and source-frame provenance.

Does not own:
    Classifying chart type/presence, detecting the inner plot viewport,
    segmenting axes/toolbars/subwindows, or identifying chart symbols.

Boundary:
    chart_detector classifies chart-like content; chart_layout_reader
    segments a detected pane; chart_viewport_detector identifies the
    drawable plot area inside it.
"""