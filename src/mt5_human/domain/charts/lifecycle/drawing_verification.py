"""Pure semantic and geometric verification of normalized drawing outcomes.

Single responsibility:
    Compare an intended drawing specification with a normalized observed
    chart-object description and determine whether domain-level invariants
    are satisfied.

Owns:
    - Checking object type, anchor count, anchor semantics, price/time values,
      geometry constraints, and permitted tolerances.
    - Classifying verified, mismatched, incomplete, and indeterminate
      outcomes with explicit reasons.
    - Applying domain tolerances and instrument precision rules supplied
      as validated value objects.

Does not own:
    - Capturing screenshots, reading pixels/OCR, detecting objects, or
      verifying toolbar interaction.
    - Deciding whether the observation is fresh or whether the chart window
      is the intended target; Application/Vision validate those facts.
    - Retrying, clicking, changing, deleting, or persisting chart objects.

Inputs/outputs:
    Inputs are a drawing specification, normalized observed-object data,
    and explicit geometry/precision constraints. Output is a pure
    verification result; missing or ambiguous observations are indeterminate.

Dependencies:
    Drawing specifications, chart geometry, instrument constraints, and
    normalized domain models only. No GUI, Vision, Application, or I/O.

Acceptance criteria:
    Verification is deterministic and independent of UI dispatch; semantic
    mismatches are distinguished from missing evidence; unknown facts never
    produce a verified result.
"""
