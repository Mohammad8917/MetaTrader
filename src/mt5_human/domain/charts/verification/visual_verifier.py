"""Pure verification of operation-specific chart-level invariants.

Single responsibility:
    Compare normalized before/after chart snapshots against explicit
    invariants required by a completed visual operation, beyond the
    correctness of any one drawing object.

Owns:
    - Checking operation-scoped invariants such as target chart identity,
      expected viewport/layout stability, and preservation of unaffected
      chart state.
    - Classifying verified, violated, incomplete and indeterminate results.
    - Reporting which invariant failed and which evidence is missing.

Does not own:
    - Capturing screenshots, OCR, pixel comparison or visual object detection.
    - Object-specific anchor/geometry correctness; lifecycle/drawing_verification.py
      owns that narrower semantic verification.
    - Ongoing chart readiness for a future workflow; application/
      chart_state_workflow.py owns readiness classification.
    - Deciding whether to retry, recover or mutate the chart.
    - Reading MT5 object APIs or terminal internals.

Inputs/outputs:
    An operation's expected chart-level invariants and normalized before/after
    snapshots in; deterministic verification result with reasons out.

Dependencies:
    Chart identity/state/layout/viewport value objects and pure domain
    policies only. No Vision, Application, GUI, storage or MT5 imports.

Acceptance criteria:
    This module consumes structured observations only; incomplete evidence
    is indeterminate; operation invariants are not duplicated by
    drawing_verification.py or chart_state_workflow.py; no side effect occurs.
"""