"""Validate screen-coordinate provenance and freshness before pointer actions.

Sole responsibility:
    Confirm that a requested screen coordinate belongs to the current
    target window, chart identity, coordinate frame and observation
    generation, then return validated coordinate/target context.

Owns:
    - Target/frame identity correlation and freshness validation.
    - Rejection of stale, mismatched or unsupported coordinate contexts.

Does not own:
    - Constructing mouse command Contracts; interaction/mouse_actions.py is
      the sole compiler of semantic pointer intents into canonical commands.
    - Image-crop offset mapping, price/time transforms or drawing geometry.
    - Toolbar policy, low-level OS calls, input dispatch or execution.

Boundary:
    Vision coordinate_mapper.py owns image-local to screen-pixel mapping.
    Domain geometry owns price/time transforms. visual_controller.py owns
    dispatch. This module validates provenance only; it does not create
    or execute a click command.
"""