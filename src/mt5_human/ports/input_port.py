"""Platform-neutral contract boundary for explicitly authorized visual input.

Single responsibility:
    Define the narrow application-facing contract for mouse and keyboard
    actions that operate the visible user interface.

Owns:
    - Typed requests and outcomes for supported pointer, click, key, and
      release operations.
    - Explicit capability declarations and unsupported-operation outcomes.
    - Preconditions needed to bind an input action to a target window,
      current frame, and calibration/version.
    - Reporting whether an action was dispatched, rejected, interrupted,
      or has an unknown outcome.

Does not own:
    - OS-specific input APIs, device drivers, coordinate transformation,
      chart geometry, toolbar discovery, or drawing semantics.
    - Workflow sequencing, retries, recovery decisions, or success
      verification; these belong to Application and observation workflows.
    - Arbitrary text/command execution, shell invocation, terminal scripting,
      MetaTrader APIs, MQL5 bridges, or trading/order operations.

Contract boundary:
    Every state-changing request must identify the target session and
    include freshness/calibration context, authorization, deadline, and
    cancellation semantics. Held keys/buttons must have a defined release
    outcome. An acknowledgement of dispatch is not proof that the intended
    UI state was achieved.

Dependencies:
    May use shared interaction contracts and platform-neutral value types.
    Must not import concrete desktop, Android, Windows, or GUI libraries.

Concurrency and safety:
    Input transactions must be serializable with a single active owner.
    Stale coordinates and mismatched target identities must be rejected.
    Cancellation must release held input where the adapter can safely do so.

Acceptance criteria:
    Calls are typed, bounded, target-bound, and capability-checked; unknown
    dispatch outcomes remain unknown; verification is external; no order
    execution or arbitrary command channel is exposed.
"""
