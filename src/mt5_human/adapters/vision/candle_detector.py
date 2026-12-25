"""Detects visible candle-shaped marks in a chart image.

Sole responsibility:
    Produce candidate pixel-space candle bodies, wicks and confidence
    observations from an already acquired chart image.

Does not own:
    OCR, axis-label reading, price/time calibration, OHLC truth recovery,
    market interpretation, chart-object detection, or UI interaction.

Boundary:
    Output is image-derived candidate geometry with frame provenance and
    uncertainty. It is not authoritative market data and must not be
    converted to prices/timestamps in this module.
"""