"""Pure reconciliation decision over intended and observed chart-object state.

Single responsibility:
    Classify whether the current observed object state satisfies, partially
    satisfies, conflicts with, or remains ambiguous against an intended
    drawing state.

Owns:
    - Applying matching, ownership, and lifecycle facts to derive a
      deterministic reconciliation classification.
    - Identifying missing, extra, changed, duplicate, protected, and
      ambiguous object conditions.
    - Returning the minimal domain-level discrepancy set and reasons.

Does not own:
    - Requesting observations, sequencing retries, planning UI actions, or
      coordinating recovery; those are Application responsibilities.
    - Reimplementing matching or duplicate-detection algorithms.
    - Clicking, mutating, deleting, persisting, or resolving ambiguity by
      assumption.

Inputs/outputs:
    Inputs are intended drawing specifications, match classifications,
    ownership facts, and current lifecycle states. Output is a pure
    reconciliation result; incomplete evidence yields unresolved.

Dependencies:
    Matching results, ownership policy values, lifecycle models, and drawing
    specifications only.

Acceptance criteria:
    Reconciliation is deterministic and side-effect free; it consumes
    matching results instead of duplicating matching; unknown ownership and
    ambiguous matches never authorize mutation.
"""
