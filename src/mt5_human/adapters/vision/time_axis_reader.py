"""Extracts visible time-axis labels and tick pixel positions.

Sole responsibility:
    Return candidate time/date text, corresponding pixel positions,
    confidence and provenance for one identified chart frame/region.

Does not own:
    General OCR engine lifecycle, price-axis extraction, timezone policy,
    candle timestamp reconstruction, scale fitting, or time-to-pixel
    transforms.

Boundary:
    chart_text_reader owns generic OCR primitives. chart_scale_reader
    composes this result with the price-axis result. Domain geometry owns
    timezone-aware time semantics and coordinate transformations.
"""