"""Geometric specification for ellipse and oval chart annotations.

Single responsibility:
    Define ellipse geometry in chart-coordinate space using an explicit
    center/radius or bounding-anchor convention.

Owns:
    - Supported ellipse construction modes and required anchor roles.
    - Center, horizontal/vertical radii, orientation if supported, and
      degeneracy constraints.
    - Validation of positive radii, finite values, and coordinate consistency.

Does not own:
    - Pixel-space drawing, screen aspect-ratio compensation, or rendering.
    - Interpreting an ellipse as a cycle, pattern, volatility signal, or forecast.
    - UI gestures, tool selection, screenshot verification, or MT5 constants.

Inputs/outputs:
    Typed chart-coordinate anchors and explicit construction mode in;
    immutable ellipse geometry or typed invalid/degenerate result out.

Dependencies:
    Drawing specifications, coordinate values, and shared geometry constraints.

Acceptance criteria:
    Anchor convention is explicit; zero/negative radii are rejected; transforms
    between chart and screen space remain outside this module.
"""