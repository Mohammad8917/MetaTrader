"""Compiles a validated drawing plan into an interaction action sequence.

Sole responsibility:
    Translate the plan's ordered anchor/gesture requirements and selected
    runtime tool capability into a platform-neutral sequence of UI intents.

Owns:
    Mapping plan steps to tool activation, anchor placement, completion and
    required adapter-level input conditions.

Does not own:
    Drawing geometry or plan validation, capability truth/catalog ownership,
    toolbar image detection, direct mouse/keyboard dispatch, post-action
    screenshot observation, object matching, or semantic verification.

Boundary:
    Domain planning supplies the validated plan. tool_selector resolves the
    requested tool capability. toolbar_navigation builds toolbar steps.
    visual_controller alone executes the assembled sequence.
"""