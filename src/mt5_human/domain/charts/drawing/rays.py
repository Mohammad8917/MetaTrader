"""Geometry for half-infinite chart rays from explicit anchor points.

Single responsibility:
    Define a ray by an origin anchor and a direction-defining second anchor,
    with extension semantics distinct from finite segments and full lines.

Owns:
    - Origin/direction anchor roles and forward half-line semantics.
    - Validation of non-zero direction vector and coordinate compatibility.
    - Explicit ray orientation and optional bounded display extent as metadata.

Does not own:
    - Finite segments (lines.py), horizontal levels, vertical time markers,
      or full trendline policy (trendlines.py).
    - Inferring a future price path, trend, support/resistance, or trade signal.
    - Choosing anchors, screen transforms, toolbar actions, rendering,
      screenshot verification, or MT5 API mapping.

Inputs/outputs:
    Two typed chart-coordinate anchors and explicit extension parameters in;
    immutable ray geometry or typed invalid/degenerate result out.

Dependencies:
    Drawing specifications, line primitives, coordinate values, and
    shared geometric constraints only.

Acceptance criteria:
    Ray origin and direction cannot be confused; zero direction is rejected;
    extension is represented semantically, not by arbitrary pixel lengths.
"""