"""General polygonal and composite geometric chart annotations.

Single responsibility:
    Define non-specialized geometric shapes that are not owned by dedicated
    line, rectangle, ellipse, arrow, channel, or analytical-tool modules.

Owns:
    - Explicit ordered vertices and closed/open path semantics.
    - Polygon validity, self-intersection policy, minimum vertex count, and
      degeneracy checks for supported shape families.
    - Composite shape membership and stable component ordering when required.
    - Neutral geometry metadata shared by supported generic shapes.

Does not own:
    - Dedicated rectangle, ellipse, arrow, line, channel, Fibonacci, Gann,
      Elliott, or pitchfork constructions.
    - Freehand pixel sampling or stroke recognition; Vision owns observation.
    - Rendering, pixel styling, UI gestures, screenshot verification, or storage.
    - Market interpretation or trading recommendations.

Inputs/outputs:
    Ordered typed chart-coordinate vertices and explicit shape kind/closure
    policy in; immutable validated shape geometry or typed validation failure.

Dependencies:
    Drawing specifications, coordinate values, and shared geometric
    constraints only.

Acceptance criteria:
    Vertex order and closure are explicit; unsupported/self-intersecting
    cases follow declared policy; generic shapes do not duplicate dedicated
    tool-family logic.
"""