"""Detects visible chart drawing-object candidates in image regions.

Sole responsibility:
    Produce candidate pixel-space observations for non-candle chart
    drawings, such as lines, rays, rectangles, labels and analytical
    overlays, with type hypotheses, confidence and frame provenance.

Does not own:
    Candle detection, canonical object identity, tool semantics, geometric
    validation, ownership decisions, matching, reconciliation, or mutation.

Boundary:
    candle_detector owns candle-shaped marks. Domain drawing specifications
    define tool meaning; Domain lifecycle policies match candidates against
    intended objects. A visual candidate is never proof of object identity.
"""