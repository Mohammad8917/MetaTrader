"""Top-level coordination of explicitly initiated application workflows.

Single responsibility:
    Accept an application-level request and coordinate the selected
    workflow's lifecycle. This is the runtime coordinator, not the owner of
    chart-specific business sequences or domain decisions.

Owns:
    - Dispatching an explicit request to the appropriate application
      workflow.
    - Establishing and propagating the operation context, deadline,
      cancellation signal, and correlation identifier.
    - Enforcing top-level admission, shutdown, and single-operation rules
      defined by application policy.
    - Collecting the final workflow outcome without rewriting its meaning.

Does not own:
    - Chart observation, market analysis, drawing plans, matching,
      reconciliation, or visual verification algorithms.
    - Mouse/keyboard mechanics, window management, screenshot capture,
      process launch, or adapter selection details.
    - Persistence schemas, database transactions, logging transports,
      metrics exporters, or evidence file formats.
    - Trading decisions or any order placement, modification, or closure.

Inputs:
    A validated application request, operation context, and references to
    the workflow interfaces made available by the composition boundary.

Outputs:
    A typed terminal outcome: completed, rejected, failed, cancelled, or
    unresolved. The original cause and any partial-work/evidence references
    must remain available; an unresolved outcome must never be reported as
    success.

Dependencies:
    May call application workflow interfaces and depend on application
    contracts, domain value objects, and declared ports. Must not import
    concrete desktop, MetaTrader, broker, storage, or GUI adapters.

Failure and resource boundary:
    Propagate cancellation and deadlines; guarantee orderly workflow
    shutdown; do not swallow exceptions or convert unknown external state
    into success. Retry policy is not implicit and must be delegated to the
    workflow that can first reconcile the external state.

Security boundary:
    Only explicitly authorized, human-supervised requests may be dispatched.
    No route to trading/order APIs may exist in this coordinator.

Acceptance criteria:
    Dispatch is deterministic; operation context reaches the selected
    workflow; cancellation and shutdown are observable; failures preserve
    their cause; no adapter or trading side effect occurs on import or
    through an unapproved workflow.
"""
