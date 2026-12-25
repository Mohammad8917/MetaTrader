"""Catalog of domain descriptions for supported chart and analytical tools.

Single responsibility:
    Define and validate the neutral catalog of tool identities, tool types,
    required anchors, geometry constraints, and declared capabilities.

Owns:
    - Stable tool identifiers and domain-level tool specifications.
    - Required/optional anchor semantics and supported geometry families.
    - Validation of catalog consistency and duplicate tool definitions.
    - Capability metadata as declarations, not proof of runtime availability.

Does not own:
    - Detecting a toolbar, selecting a tool, or clicking UI controls.
    - Claiming a tool is supported by every MT5 build, broker, or platform.
    - Executing drawings, computing market signals, or persisting user state.

Boundary:
    Runtime availability must be confirmed by the relevant adapter and
    verified against the actual terminal/build/platform. The catalog alone
    never authorizes an action.

Dependencies:
    Drawing specifications, constraints, and neutral capability value
    objects only. No GUI, Vision, Application, storage, or MetaTrader SDK.

Acceptance criteria:
    Tool definitions are unique and internally valid; unsupported or
    unverified runtime capabilities remain unavailable; no UI side effect.
"""
