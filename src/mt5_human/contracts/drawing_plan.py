"""Typed boundary contract for producing validated drawing plans.

Sole responsibility:
    Define request/result/protocol types for asking Domain planning
    capabilities to turn an explicit drawing intent into a validated,
    side-effect-free drawing plan.

Owns:
    - Drawing-plan request identity and correlation metadata.
    - Typed plan result and validation/rejection diagnostics.
    - Explicit planned, rejected, unsupported, cancelled and invalid states.
    - References to the canonical tool specification and chart/calibration
      context used to validate the plan.

Does not own:
    - Tool geometry formulas, chart-object observation schemas, matching,
      ownership policy, reconciliation or visual verification.
    - Toolbar selection, mouse/keyboard commands, execution sequencing,
      screenshot acquisition, or MT5 access.
    - Application workflow decisions or persistence implementation.

Inputs and outputs:
    The request carries user intent, target chart context and required
    domain inputs. The result carries an immutable plan or explicit
    diagnostics. A plan describes intended geometry and preconditions; it
    does not authorize or perform an action.

Dependencies:
    May reference canonical Domain drawing specifications and plan value
    objects. Must not depend on concrete adapters, UI libraries or storage.

Non-duplication:
    chart_objects.py owns observed/intended chart-object boundary data.
    interaction.py owns low-level visual input command/result contracts.
    This module owns only plan-production contracts and must not redefine
    either boundary.

Acceptance criteria:
    Rejected, planned, cancelled and unsupported outcomes are distinct;
    plan creation has no side effects; no UI command or trading operation
    can be expressed here.
"""