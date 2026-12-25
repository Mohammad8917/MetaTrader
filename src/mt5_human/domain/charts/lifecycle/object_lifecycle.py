"""Pure chart-object lifecycle state model and transition invariants.

Single responsibility:
    Define valid states and deterministic transitions for the lifecycle of
    one chart-object intent/record, independent of how actions are executed.

Owns:
    - Lifecycle states such as planned, authorized, pending, observed,
      verified, rejected, failed, and unresolved where required by contracts.
    - Legal transition rules and invariants between those states.
    - Prevention of impossible transitions, including unresolved-to-verified
      without new evidence.

Does not own:
    - Orchestrating create/update/delete/reconcile/recovery workflows.
    - Implementing the create, update, deletion, matching, or recovery
      algorithms owned by their focused modules.
    - Clicking, observing, persisting, retrying, or controlling MT5.
    - Collapsing all lifecycle operations into a single service.

Inputs/outputs:
    Inputs are immutable lifecycle state and a proposed transition with
    relevant evidence references. Output is an allowed transition or a
    typed rejection with reason.

Dependencies:
    Chart-object domain models and pure policy/value objects only.

Acceptance criteria:
    Transitions are deterministic; illegal transitions are rejected;
    unresolved outcomes cannot be promoted without fresh verification;
    no I/O or orchestration occurs.
"""
