"""Geometric definitions and validation for parallel chart channels.

Single responsibility:
    Define channel constructions from their boundary-defining anchors and
    validate the mathematical relationship between the channel boundaries.

Owns:
    - Parallel, equidistant channel geometry and supported anchor conventions.
    - Construction of upper/lower boundaries from the declared baseline and
      offset anchors, including direction and width semantics.
    - Validation for parallelism, non-zero width, anchor ordering, and
      consistent price/time coordinate spaces.
    - Explicit handling of channel direction and boundary identity.

Does not own:
    - Deciding whether a channel is bullish/bearish, valid market structure,
      a breakout, support/resistance, or a trading opportunity.
    - Detecting swing points, choosing anchors from candles, or analyzing data.
    - UI tool selection, mouse gestures, screenshot verification, or persistence.

Inputs/outputs:
    Typed chart-coordinate anchors and explicit construction mode in;
    immutable channel geometry with named boundaries or typed validation
    failure out. Collinear/degenerate inputs are not silently repaired.

Dependencies:
    Drawing specifications, coordinates, transforms-independent geometry
    primitives, and shared constraints only.

Acceptance criteria:
    Boundary identity and anchor semantics are explicit; parallelism and
    width are testable numerically; invalid or ambiguous geometry is rejected.
"""