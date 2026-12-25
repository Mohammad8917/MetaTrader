"""Maps image-local pixel coordinates into the captured screen coordinate frame.

Sole responsibility:
    Apply crop offsets, display-origin metadata and frame identity to convert
    coordinates between image-local and screen-pixel spaces.

Does not own:
    Price/time conversion, chart-scale mathematics, calibration fitting,
    chart geometry, coordinate freshness policy, or input dispatch.

Boundary:
    Domain geometry owns pixel-to-price/time transforms. Interaction owns
    checking that a screen coordinate belongs to the current target/frame
    before requesting input. A mapping is invalid when its source frame or
    display geometry no longer matches.
"""