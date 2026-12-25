"""Resolves a requested drawing tool to a verified runtime capability.

Sole responsibility:
    Match the canonical Domain tool identifier and required interaction
    semantics against the runtime capability profile for the active
    platform, terminal build and chart context.

Does not own:
    Defining drawing geometry, claiming support from catalog membership
    alone, detecting toolbar icons, clicking controls, or executing gestures.

Boundary:
    Domain drawing specifications define tool meaning.
    The capability profile is populated only from verified adapter support.
    toolbar_navigation handles visible UI navigation after selection.
    Unsupported or unverified tools are rejected explicitly.
"""