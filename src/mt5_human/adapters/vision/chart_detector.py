"""Detects whether an image contains a MetaTrader-like chart surface.

Sole responsibility:
    Classify chart presence/type candidates from visual evidence and report
    confidence and frame provenance.

Does not own:
    Exact outer chart-region bounding boxes, plot viewport detection,
    internal layout segmentation, symbol/timeframe OCR, chart identity
    policy, or terminal/session readiness.

Boundary:
    chart_region_detector owns outer chart-pane bounds; chart_layout_reader
    owns internal region segmentation; chart_text_reader extracts visible
    text. This detector must not repeat those algorithms.
"""