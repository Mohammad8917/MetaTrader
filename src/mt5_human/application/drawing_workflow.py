"""Orchestrate the authorized visual drawing use-case lifecycle on a chart.

Single responsibility:
    Coordinate a drawing request from validated intent and Domain planning
    through authorization, capability resolution, visual execution,
    independent observation, reconciliation and truthful outcome reporting.

Owns:
    - Validating request identity, target chart and explicit user authorization.
    - Obtaining a side-effect-free plan from Domain policies.
    - Invoking Domain lifecycle policies for ownership/protection and
      operation-eligibility decisions, then enforcing their outcomes as
      workflow preconditions.
    - Sequencing tool-capability resolution, visual input and post-action
      observation/verification through declared interfaces.
    - Coordinating reconciliation and returning completed, rejected, failed,
      cancelled or unresolved outcomes with evidence references.

Does not own:
    - Market analysis or deciding whether a drawing is analytically useful.
    - Drawing geometry, matching, ownership classification, lifecycle
      eligibility algorithms or pixel-to-chart coordinate transformation.
    - Low-level mouse/keyboard drivers, toolbar pixel locations or OS
      window management.
    - Persistence implementation, screenshot encoding or evidence retention.
    - Any trading/order action.

Safety and recovery:
    Unknown/user-owned objects remain protected according to Domain policy.
    Recheck chart identity and calibration before each state-changing sequence.
    After timeout or lost acknowledgement, obtain a fresh observation and
    reconcile before any retry. Cancellation must request held-input release
    through the Interaction boundary.

Dependencies:
    Coordinates Domain policies, Contracts, Ports and Application workflows.
    Must not import concrete desktop, MetaTrader, broker or storage adapters.

Acceptance criteria:
    No action occurs without explicit authorization and valid Domain
    preconditions; every action is independently verified; unknown outcomes
    remain unresolved; retries follow reconciliation; no order operation is
    reachable.
"""