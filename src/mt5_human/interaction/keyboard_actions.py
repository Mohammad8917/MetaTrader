"""Translates approved keyboard intents into typed input commands.

Sole responsibility:
    Map a narrow set of semantic, allowlisted keyboard intents to the
    platform-neutral keyboard command contract, including bounded key
    duration and required release behavior.

Does not own:
    Deciding user authorization, unrestricted shortcut execution, terminal
    commands, OS keyboard APIs, sequence orchestration, or chart semantics.

Boundary:
    interaction_policy approves the intent; visual_controller dispatches
    the command through the input port. Trading/order-related shortcuts are
    never representable as permitted intents.
"""