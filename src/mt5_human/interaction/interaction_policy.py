"""Applies technical safety policy to proposed visual input commands.

Sole responsibility:
    Decide whether an interaction command belongs to the allowlisted,
    bounded, non-trading visual capability surface and satisfies technical
    constraints such as target identity, input ownership and limits.

Does not own:
    User consent or business authorization, drawing semantics, market
    analysis, chart readiness, command execution, or adapter implementation.

Boundary:
    Application verifies user authorization and workflow preconditions.
    This policy independently rejects unsafe or unsupported input intents.
    It must deny order submission/modification/closure shortcuts and must
    not infer permission from a tool being present in a toolbar.
"""