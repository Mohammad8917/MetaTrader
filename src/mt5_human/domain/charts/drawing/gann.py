"""Geometric definitions for explicitly parameterized Gann drawing tools.

Single responsibility:
    Define the geometry and parameter constraints of supported Gann angle,
    fan, grid, or box constructions, without assigning predictive meaning.

Owns:
    - Each supported Gann construction's anchor count/order and orientation.
    - Explicit price-to-time scale assumptions and angle ratio parameters.
    - Deterministic generation of angle rays/grid lines from user-supplied
      anchors and declared scale units.
    - Validation that price/time units and scale normalization are explicit.

Does not own:
    - Inferring a market square, forecasting price/time turns, or validating
      Gann theory as a predictive method.
    - Choosing anchors from historical data or analyzing market structure.
    - Screen-pixel angle calculation without chart-scale context.
    - Toolbar interaction, rendering, MT5 constants, or persistence.

Inputs/outputs:
    User-supplied anchors, explicit price/time normalization, supported Gann
    mode, and ratios in; immutable geometric primitives or typed validation
    failure out. Missing scale assumptions must not be guessed.

Dependencies:
    Drawing specifications, geometry/scale values, coordinates, and shared
    constraints only.

Acceptance criteria:
    Angle semantics are tied to explicit scale assumptions; unsupported or
    ambiguous modes fail closed; results are deterministic and non-predictive.
"""