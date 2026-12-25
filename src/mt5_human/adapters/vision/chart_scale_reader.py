"""Composes price- and time-axis observations into one scale observation.

Sole responsibility:
    Coordinate price_axis_reader and time_axis_reader outputs for the same
    frame and chart region, then emit a provenance-linked scale-observation
    envelope with explicit completeness and confidence.

Does not own:
    OCR implementation, axis tick detection, numeric/time interpretation,
    scale mathematics, calibration transforms, or cross-frame state change.

Boundary:
    price_axis_reader and time_axis_reader are the only owners of their
    respective axis extraction. domain/charts/geometry owns scale semantics
    and pixel-to-price/time transforms. scale_observer is a consolidation
    candidate and must not implement a parallel extraction pipeline.
"""