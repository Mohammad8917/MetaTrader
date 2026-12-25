"""Extracts visible price-axis labels and tick pixel positions.

Sole responsibility:
    Return candidate price text, corresponding pixel positions, confidence
    and provenance for one identified chart frame/region.

Does not own:
    General OCR engine lifecycle, time-axis extraction, numeric scale
    fitting, price-to-pixel transforms, market-data validation, or readiness.

Boundary:
    chart_text_reader owns generic OCR primitives. chart_scale_reader
    composes this result with the time-axis result. Domain geometry owns
    interpretation and transformation of the resulting scale.
"""