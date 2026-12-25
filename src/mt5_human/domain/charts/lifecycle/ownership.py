"""Pure provenance and protection policy for chart-object ownership.

Single responsibility:
    Classify chart-object ownership from trusted provenance facts and decide
    the default protection policy associated with that classification.

Owns:
    - Ownership categories such as application-owned, user-owned, and unknown.
    - Rules for trusted creation provenance and ownership evidence.
    - Default protection decisions and explicit reasons.

Does not own:
    - Discovering objects, reading screenshots, or inferring ownership from
      appearance, names, colors, or visual similarity alone.
    - Creating, editing, deleting, matching, or persisting chart objects.
    - Storing credentials or mutable registry state.

Inputs/outputs:
    Inputs are normalized identity/provenance facts. Output is an ownership
    classification and protection decision. Missing or conflicting
    provenance yields unknown and protected.

Dependencies:
    Chart-object identity/value objects and pure policy types only.

Acceptance criteria:
    Unknown and user-owned objects are protected by default; visual similarity
    never proves ownership; decisions are deterministic and side-effect free.
"""
