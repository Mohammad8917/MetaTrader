"""Immutable ordered representation of interaction commands.

Sole responsibility:
    Represent a bounded sequence of typed interaction commands with
    preconditions, ordering constraints, correlation identity and expected
    adapter-level completion conditions.

Owns:
    Sequence structure and validation of its internal consistency only.

Does not own:
    Drawing-plan semantics, tool selection, permission decisions, command
    dispatch, OS input, screenshot interpretation, or visual verification.

Boundary:
    drawing_interactor and chart_navigation may construct sequences.
    visual_controller is the only owner of executing a sequence. Command
    and result shapes come from contracts/interaction.py; do not redefine
    them here.
"""