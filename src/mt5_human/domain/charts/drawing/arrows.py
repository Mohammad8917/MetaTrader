"""Geometric specifications for chart arrows and directional markers.

Single responsibility:
    Define the geometry, anchor semantics, orientation, and visual-independent
    properties of arrow-shaped chart annotations.

Owns:
    - Arrow variants supported by the domain, such as single-anchor markers
      and explicitly defined two-anchor directional arrows.
    - Anchor cardinality/order, direction vector, head/tail semantics, and
      minimum non-degenerate geometry.
    - Neutral style attributes that affect geometry or identity, not pixels.

Does not own:
    - Interpreting an arrow as buy/sell advice, a signal, or a trade instruction.
    - Selecting toolbar icons, drawing with a mouse, or verifying screenshots.
    - Pixel dimensions, colors/fonts rendering, MT5 object constants, or storage.

Inputs/outputs:
    Typed chart-coordinate anchors and validated arrow parameters in;
    immutable arrow specification or explicit degeneracy/validation failure out.

Dependencies:
    Canonical drawing specifications, coordinate values, and shared
    geometric constraints only.

Acceptance criteria:
    Direction and anchor order are unambiguous; zero-length directional arrows
    are rejected unless the selected marker type explicitly permits one point;
    no trading meaning is inferred from orientation.
"""