"""Validates click target freshness and creates typed click commands.

Sole responsibility:
    Ensure a requested screen-pixel click is bound to the current target
    window, chart identity, coordinate frame and observation generation,
    then produce a bounded input command.

Does not own:
    Image-crop offset mapping, price/time transforms, drawing geometry,
    toolbar policy, low-level OS calls, or command execution.

Boundary:
    Vision coordinate_mapper owns image-local to screen-pixel mapping.
    Domain geometry owns price/time to pixel transformations.
    visual_controller owns dispatch. Stale or mismatched frames are rejected.
"""