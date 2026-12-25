"""Core geometry for finite straight-line chart drawings.

Single responsibility:
    Define a finite straight segment between two explicit chart-coordinate
    anchors, including its endpoint and direction semantics.

Owns:
    - Two-anchor segment specification and stable start/end roles.
    - Segment length/degeneracy and coordinate-space compatibility checks.
    - Explicit endpoint inclusion and optional extension metadata only when
      the selected line kind defines it.

Does not own:
    - Infinite trendlines, half-infinite rays, horizontal/vertical special
      lines, or multi-boundary channels; dedicated modules own those.
    - Market trend interpretation, support/resistance, or signal generation.
    - Pixel transforms, UI gestures, rendering, screenshot verification,
      MT5 object enums, or persistence.

Inputs/outputs:
    Two typed chart-coordinate anchors and line parameters in; immutable
    segment geometry or typed invalid/degenerate result out.

Dependencies:
    Drawing specifications, coordinate values, and shared geometry constraints.

Acceptance criteria:
    Start/end ordering is stable; coincident anchors are rejected unless a
    marker/point primitive is explicitly selected; no implicit infinite
    extension is introduced.
"""