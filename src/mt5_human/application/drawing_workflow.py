"""Coordinates authorized visual drawing operations on a chart.

Single responsibility:
    Orchestrate the lifecycle of a drawing request from validated intent
    through planning, authorization, visual execution, independent
    observation, and reconciliation.

Owns:
    - Validating the request, target chart identity, and explicit user
      authorization.
    - Obtaining or validating a drawing plan produced by domain policies.
    - Checking object ownership/protection and preconditions before action.
    - Sequencing tool selection, visual input, and post-action verification
      through declared interfaces.
    - Reconciling intended and observed chart-object state.
    - Returning completed, rejected, failed, cancelled, or unresolved
      outcomes with evidence references.

Does not own:
    - Market analysis or deciding whether a drawing is analytically useful.
    - Drawing geometry/matching/ownership algorithms or pixel-to-chart
      coordinate transformation.
    - Low-level mouse/keyboard drivers, toolbar pixel locations, or OS
      window management.
    - Persistence implementation, screenshot encoding, or evidence
      retention.
    - Any trading/order action.

Inputs:
    An explicit user-authorized drawing command, validated chart observation,
    drawing plan, chart/calibration identity, and operation context.

Outputs:
    A traceable drawing-operation result including intended state, observed
    state, verification evidence, and a truthful terminal status. An
    ambiguous result is unresolved, never successful.

Safety and recovery:
    Never mutate or delete unknown/user-owned objects unless an explicit
    ownership policy grants permission. Recheck chart identity and
    calibration before each state-changing sequence. Do not blindly retry
    after timeout or lost acknowledgement; obtain a fresh observation and
    reconcile first. Cancellation must release held input through the
    interaction boundary.

Dependencies:
    May coordinate domain drawing policies, visual interaction interfaces,
    observation/verification workflows, and evidence interfaces. Must not
    import concrete desktop, MetaTrader, broker, or storage adapters.

Acceptance criteria:
    No action occurs without explicit authorization and valid preconditions;
    every action is independently verified; unknown outcomes remain
    unresolved; retries follow reconciliation; no order operation is
    reachable.
"""
