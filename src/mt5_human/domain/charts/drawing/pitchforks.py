"""Geometric constructions and validation for Andrews-style pitchforks.

Single responsibility:
    Define pitchfork geometry from three explicitly ordered pivot anchors
    and a declared median-line construction.

Owns:
    - Anchor roles for first pivot, central pivot, and second outer pivot.
    - Median-line midpoint construction and parallel upper/lower boundaries.
    - Validation of non-collinear/degenerate configurations, direction,
      parallelism, and optional line-extension semantics.
    - Explicit variant parameters only where their geometry is defined.

Does not own:
    - Detecting pivots from candles, deciding which pivot is meaningful,
      or interpreting price reactions at pitchfork boundaries.
    - Predicting price, generating trading signals, or recommending trades.
    - Generic channel geometry beyond pitchfork-specific construction.
    - UI gestures, tool selection, screenshot verification, or MT5 APIs.

Inputs/outputs:
    Three typed, ordered price/time anchors and explicit variant parameters
    in; immutable median/boundary geometry or typed validation failure out.

Dependencies:
    Drawing specifications, line/channel primitives, coordinates, and
    shared geometric constraints only.

Acceptance criteria:
    Anchor ordering and median-line formula are explicit; degenerate inputs
    are rejected; output is deterministic and carries no market opinion.
"""