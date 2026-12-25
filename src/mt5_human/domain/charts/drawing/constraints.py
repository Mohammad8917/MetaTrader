"""Shared pure geometric constraints for chart drawing specifications.

Project: MetaTrader; version: 0.1.0; Python: 3.13–3.15 plus later verified stable releases; author: mohamad hasanzadeh; repository: https://github.com/Mohammad8917/MetaTrader.

Single responsibility:
    Provide reusable validation primitives for anchor cardinality/order,
    coordinate-space compatibility, numeric ranges, and non-degenerate
    geometric invariants used by drawing-tool modules.

Owns:
    - Reusable checks for finite values, explicit units, valid ranges,
      minimum/maximum anchor counts, and ordered anchor roles.
    - Shared geometric predicates only when their semantics are identical
      across multiple drawing tools.
    - Typed, explainable validation failures identifying the violated rule.

Does not own:
    - Tool-specific geometry or parameter policy; each tool module owns those.
    - Market interpretation, screen-coordinate generation, calibration,
      MT5 interaction, object mutation, or UI verification.
    - Silent coercion, implicit unit conversion, or rounding away invalid input.

Dependencies:
    Canonical drawing specifications and chart geometry value objects only.
    No Application, Vision, adapter, storage, broker, or MetaTrader SDK imports.

Acceptance criteria:
    Constraints are deterministic and side-effect free; shared rules are not
    reimplemented in individual modules; failures identify the exact invalid
    invariant and never convert invalid input into a valid drawing.
"""