"""Pure eligibility and invariant checks for updating a chart object.

Single responsibility:
    Validate whether a proposed change to an identified chart object is
    semantically and geometrically permitted.

Owns:
    - Comparing current and proposed normalized object specifications.
    - Enforcing object-type constraints, anchor cardinality, geometry
      validity, and immutable/protected properties.
    - Returning an update validation result with explicit violations.

Does not own:
    - Locating the object visually, selecting it, dragging anchors, or
      dispatching mouse/keyboard input.
    - Ownership discovery, general matching, or workflow authorization.
    - Applying the update, persisting it, or verifying the resulting screen.

Inputs/outputs:
    Inputs are current/proposed drawing specifications plus ownership and
    instrument/geometry facts. Output is a pure allow/deny/indeterminate
    validation result.

Dependencies:
    Drawing specifications, geometry constraints, and ownership facts only.

Acceptance criteria:
    Invalid geometry and protected-object updates are rejected; missing
    identity/ownership facts are not treated as permission; no side effect
    occurs in this module.
"""
