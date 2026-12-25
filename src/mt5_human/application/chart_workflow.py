"""Coordinates the application use case for inspecting and working with a chart.

Single responsibility:
    Coordinate the chart-level use case across observation, analysis,
    drawing-plan preparation, optional drawing execution, and independent
    visual verification. It defines sequence and acceptance flow; it does
    not implement the algorithms owned by those capabilities.

Owns:
    - Validating that the requested chart workflow is permitted and that
      required prerequisites are available.
    - Requesting a sufficiently current chart observation.
    - Passing validated observations to the analysis workflow.
    - Routing an approved drawing proposal to the drawing workflow only
      when the user has explicitly authorized that operation.
    - Requesting a fresh post-operation observation and reconciling the
      observed result with the intended result.
    - Returning a traceable outcome, including partial or unresolved work.

Does not own:
    - Pixel processing, OCR, chart detection, coordinate calibration, or
      market-structure algorithms.
    - Drawing geometry calculations, object ownership rules, matching
      algorithms, or low-level interaction commands.
    - Terminal process/window lifecycle, persistence implementation, or
      evidence serialization.
    - Automatic trading, signal-to-order conversion, or order execution.

Inputs:
    A user-initiated chart request, chart/session identity, operation
    context, and application workflow interfaces.

Outputs:
    A structured chart-workflow result containing the observation and
    analysis references, any proposed drawing plan, verification status,
    and an explicit completed/rejected/failed/cancelled/unresolved outcome.
    A proposal is not an executed action; execution is never implied.

Dependencies:
    May coordinate other application workflows and use domain contracts,
    value objects, and declared ports. Must not depend on concrete OS,
    desktop, MetaTrader, broker, vision-library, or storage adapters.

Safety and consistency:
    Revalidate chart identity, observation freshness, and authorization
    before any state-changing visual action. Require independent post-action
    observation. If the result is ambiguous, preserve an unresolved outcome
    and reconcile before considering any retry. Unknown or user-owned chart
    objects must not be modified or deleted.

Acceptance criteria:
    The workflow sequence is explicit and testable; analysis and drawing
    responsibilities remain delegated; execution requires explicit
    authorization; post-action verification is independent; ambiguous
    outcomes are never marked successful; no order-related capability is
    reachable.
"""
