"""Fibonacci extension and projection geometry from explicit user anchors.

Single responsibility:
    Define extension/projection levels calculated from a declared three-point
    price/time structure and an explicit ratio profile.

Owns:
    - Three-anchor semantics (initial move, retracement, projection origin)
      and the direction/orientation of the projected leg.
    - Extension ratio definitions and deterministic projected price levels.
    - Validation of anchor ordering, ratio profiles, and instrument tick-size
      quantization.
    - Distinguishing extension geometry from two-anchor retracement geometry.

Does not own:
    - Selecting swing points or deciding which direction price will move.
    - Forecasting, target recommendations, trade sizing, or order placement.
    - Fibonacci retracement definitions; fibonacci.py owns those.
    - UI drawing, screen transforms, rendering, or MT5 API integration.

Inputs/outputs:
    Three explicit typed anchors, extension ratios, and instrument precision
    in; immutable projected-level specifications or typed validation failure.
    Incomplete/ambiguous anchor sequences remain invalid or indeterminate.

Dependencies:
    Drawing specifications, price/time coordinates, and instrument constraints.

Acceptance criteria:
    Projection formula and anchor roles are explicit; retracement and extension
    semantics cannot be confused; output is deterministic and tick-valid.
"""