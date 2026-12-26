"""Build the toolbar-activation sub-sequence for a verified selected capability.

Sole responsibility:
    Use current frame-bound toolbar candidates and an already resolved
    runtime capability to construct the bounded visible activation sub-sequence.

Owns:
    - Matching the resolved capability identity to supplied visual candidates.
    - Ordering the toolbar-specific activation steps and their preconditions.

Does not own:
    - Semantic drawing-tool choice or runtime capability truth.
    - Toolbar pixel detection, direct clicking, geometry validation or
      drawing-plan authorization.
    - The complete drawing interaction sequence; drawing_interactor.py
      composes this sub-sequence with anchor placement and completion steps.
    - Input dispatch or claims that activation succeeded.

Boundary:
    Vision toolbar_detector supplies visual candidates. tool_selector supplies
    the already verified capability identity. visual_controller dispatches
    the final sequence. An icon match alone proves neither support nor activation.
"""