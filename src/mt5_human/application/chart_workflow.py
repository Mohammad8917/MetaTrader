"""Coordinates the chart-level user use case without duplicating specialist workflows.

Single responsibility:
    Validate and route a user-requested chart use case to the appropriate
    application workflow, then assemble the overall chart-use-case result.
    This module is a router/composer, not the owner of observation,
    analysis, drawing execution, verification, or recovery algorithms.

Owns:
    - Validating the requested chart-level use case and required scope.
    - Routing initial observation requests to market_observation.
    - Routing analysis requests to analysis_workflow.
    - Routing explicitly authorized drawing requests to drawing_workflow.
    - Combining specialist workflow references and statuses into one
      chart-level result without re-running their decisions.
    - Reporting partial completion and unresolved specialist outcomes.

Does not own:
    - Capturing screenshots, running Vision, or validating image quality.
    - Classifying chart state or deciding technical readiness.
    - Analysis algorithms, drawing plans, drawing execution, matching,
      reconciliation, or post-drawing verification.
    - Recovery decisions, input dispatch, terminal lifecycle, or persistence.
    - Any trading/order action.

Inputs:
    A user-initiated chart request, target chart/session identity, explicit
    authorization where a state-changing operation is requested, and
    application workflow interfaces.

Outputs:
    A chart-use-case result containing references and statuses returned by
    specialist workflows. It must preserve their rejected, failed,
    cancelled, partial, and unresolved states without upgrading them.

Dependencies:
    May coordinate application workflows and platform-neutral contracts.
    Must not import concrete OS, desktop, MetaTrader, broker, Vision-library,
    or storage adapters.

Safety:
    A drawing proposal is not permission to execute. The drawing workflow
    alone owns drawing authorization checks and the complete drawing
    lifecycle. This router must not dispatch mouse/keyboard input or retry
    a specialist workflow based on an ambiguous result.

Acceptance criteria:
    Every specialist responsibility has one owner; this module only routes
    and composes results; no duplicate verification/reconciliation path
    exists; no order-related capability is reachable.
"""