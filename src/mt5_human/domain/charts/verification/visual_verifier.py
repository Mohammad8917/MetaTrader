"""Pure verification of normalized chart-state invariants after visual operations.

Single responsibility:
    Evaluate whether a newly observed, normalized chart state satisfies
    specified chart-level invariants that are broader than one drawing object.

Owns:
    - Comparing expected and observed chart-level state properties.
    - Checking invariants such as target chart identity, expected viewport/
      layout stability, and preservation of unaffected chart state.
    - Classifying verified, violated, incomplete, and indeterminate results.

Does not own:
    - Capturing screenshots, OCR, pixel comparison, or visual object detection.
    - Object-specific anchor/geometry verification; drawing_verification.py
      owns that narrower responsibility.
    - Deciding whether to retry, recover, or mutate the chart.
    - Reading MT5 object APIs or terminal internals.

Inputs/outputs:
    Expected chart-state constraints and normalized before/after state
    snapshots in; deterministic verification result with reasons out.

Dependencies:
    Chart identity/state/layout/viewport value objects and pure domain
    policies only. No Vision, Application, GUI, storage, or MT5 imports.

Acceptance criteria:
    This module consumes structured observations only; incomplete evidence
    is indeterminate; chart-level invariants are not duplicated by
    drawing_verification.py; no external side effect occurs.
"""
