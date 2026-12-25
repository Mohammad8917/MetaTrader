"""Extracts visible chart text through OCR and preserves visual provenance.

Sole responsibility:
    Return text candidates, pixel bounding boxes, confidence and source
    frame references for visible labels and annotations.

Does not own:
    Deciding the semantic meaning of labels, interpreting symbol/timeframe
    identity, reading price/time axes as structured scales, detecting
    drawing geometry, or controlling the terminal.

Boundary:
    Specialized axis readers may consume OCR primitives, but must not
    duplicate a general OCR engine or silently replace unreadable text with
    inferred values.
"""