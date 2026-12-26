"""Platform-neutral data schemas for Domain drawing-plan production.

Sole responsibility:
    Define the request/result data exchanged when an explicit drawing intent
    is evaluated into a validated, side-effect-free Domain drawing plan.

Owns:
    - Drawing-plan request identity and correlation metadata.
    - Immutable plan-result data and validation/rejection diagnostics.
    - Explicit planned, rejected, unsupported, cancelled and invalid states.
    - References to the canonical tool specification and chart/calibration
      context used to validate the plan.

Does not own:
    - Callable Protocols, I/O, workflow orchestration or persistence.
    - Tool geometry formulas, chart-object observation schemas, matching,
      ownership policy, reconciliation or visual verification.
    - Toolbar selection, mouse/keyboard commands, execution sequencing,
      screenshot acquisition or MT5 access.

Boundary:
    The request/result types are data schemas only. Ports own callable
    Protocols and consume/return these canonical values. A plan describes
    intended geometry and preconditions; it does not authorize or perform
    an action.

Non-duplication:
    chart_objects.py owns observed/intended chart-object boundary data.
    interaction.py owns low-level visual input command/result data.
    This module must not redefine either boundary.

Acceptance criteria:
    Planned, rejected, cancelled and unsupported outcomes are distinct;
    plan creation has no side effects; no UI or trading operation is expressible.
"""