"""Builds bounded visual navigation sequences for a chart viewport.

Sole responsibility:
    Translate an explicit navigation intent, such as pan or zoom, into
    typed interaction commands with target chart and viewport preconditions.

Does not own:
    Deciding analytical zoom/pan policy, interpreting market direction,
    drawing tools, toolbar selection, coordinate transform mathematics,
    or executing input commands.

Boundary:
    Application supplies the navigation intent and authorization.
    Domain geometry/viewport contracts supply coordinate semantics.
    visual_controller executes the resulting action sequence.
"""