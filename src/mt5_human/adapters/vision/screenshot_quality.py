"""Assesses whether a captured image is suitable for visual observation.

Sole responsibility:
    Measure image-level quality signals such as dimensions, blur, clipping,
    occlusion, contrast and capture completeness, and report limitations.

Does not own:
    Chart detection, OCR, object recognition, semantic correctness,
    calibration, chart readiness decisions, or screenshot persistence.

Boundary:
    Returns quality evidence for market_observation to apply its acceptance
    policy. It must not independently authorize drawing or declare a chart
    workflow ready.
"""