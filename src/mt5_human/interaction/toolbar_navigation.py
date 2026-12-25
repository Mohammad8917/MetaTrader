"""Builds visual navigation steps for a selected toolbar capability.

Sole responsibility:
    Use current toolbar observations to identify the visible control
    corresponding to an already selected runtime tool capability and
    construct a bounded activation sequence.

Does not own:
    Choosing which tool satisfies a drawing specification, detecting
    toolbar pixels, direct clicking, geometry validation, or drawing plan
    authorization.

Boundary:
    Vision toolbar_detector supplies visual candidates.
    tool_selector supplies the verified capability identity.
    visual_controller dispatches the resulting sequence. An icon match
    alone does not establish that the tool is supported or activated.
"""