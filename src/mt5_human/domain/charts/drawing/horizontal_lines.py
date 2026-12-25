"""Geometry for horizontal price-aligned chart lines.

Single responsibility:
    Define a horizontal line at one explicit price value across a declared
    chart-time extent or supported infinite horizontal extent.

Owns:
    - Single-price anchor semantics and optional finite time-bound semantics.
    - Horizontal orientation invariant in price/time chart coordinates.
    - Validation and tick-size quantization of the represented price.
    - Distinguishing finite horizontal segments from full-width level lines
      through explicit extent metadata.

Does not own:
    - Vertical lines, rays, or arbitrary two-point lines.
    - Deciding that a level is support, resistance, entry, stop, or target.
    - Selecting prices from market data, snapping to highs/lows, or analysis.
    - Screen width, toolbar interaction, rendering, or MT5 object constants.

Inputs/outputs:
    Explicit price, optional time extent, and instrument precision in;
    immutable horizontal-line specification or typed validation failure out.

Dependencies:
    Drawing specifications, price/time coordinates, instrument constraints,
    and shared geometry constraints only.

Acceptance criteria:
    Price is finite and tick-valid; horizontal orientation cannot be ambiguous;
    unspecified extent is never silently treated as infinite.
"""