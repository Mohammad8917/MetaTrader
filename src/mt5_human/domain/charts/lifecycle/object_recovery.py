"""Pure domain rules for determining whether a chart-object operation is resumable.

Single responsibility:
    Evaluate whether a previously planned or partially completed object
    operation is safe to resume from verified domain facts.

Owns:
    - Evaluating idempotency and precondition invariants for a specific
      operation type.
    - Classifying resumability as safe, unsafe, or indeterminate from
      ownership, lifecycle state, matching result, and evidence freshness.
    - Returning reasons and required evidence without initiating recovery.

Does not own:
    - Recovery workflow sequencing, fresh observation requests, retries,
      checkpoints, or human-review orchestration; Application owns these.
    - Object matching, ownership classification, change detection, or
      mutation execution; it consumes their results.
    - Guessing the outcome of an unacknowledged action.

Inputs/outputs:
    Inputs are the original operation intent, current lifecycle state,
    ownership/matching facts, and evidence metadata. Output is a pure
    resumability decision; absent or conflicting facts yield indeterminate.

Dependencies:
    Lifecycle, ownership, matching result, and drawing specification value
    objects only. No Application, Vision, platform, storage, or MT5 imports.

Acceptance criteria:
    No blind retry is authorized; unknown ownership or state is not resumable;
    only proven safe/idempotent transitions can be marked resumable.
"""
