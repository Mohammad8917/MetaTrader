"""Trendline geometry and extension semantics for chart annotations.

Single responsibility:
    Define a trendline as an infinite or explicitly bounded straight
    geometric line derived from two user-specified price/time anchors.

Owns:
    - Two-anchor trendline specification and stable anchor roles.
    - Line equation in price/time chart coordinates and explicit extension
      policy (none, forward, backward, or both where supported).
    - Validation for coincident anchors, slope/domain validity and the
      trendline's declared instrument-precision/tick-alignment requirements.
    - Any trendline-specific tick-alignment rule, deterministic rounding
      policy and quantization-displacement check; retain the unrounded input.
    - Distinction between trendline semantics and finite line segments/rays.

Does not own:
    - Deciding whether the line represents an uptrend/downtrend, whether it
      is respected by price, or whether a breakout has occurred.
    - Detecting swing points, selecting anchors, or generating market signals.
    - Horizontal/vertical special lines, finite segments, or rays.
    - UI gestures, pixel transforms, toolbar selection, rendering, or MT5 APIs.

Inputs/outputs:
    Two explicit typed price/time anchors and extension policy in; immutable
    trendline equation/specification or typed validation failure out.

Dependencies:
    Drawing specifications, line/ray primitives, coordinate values, and
    instrument constraints only.

Acceptance criteria:
    Extension semantics are explicit and deterministic; vertical-line
    singularities are routed to vertical_lines.py; invalid precision/anchors
    are rejected; any tick alignment is explicit, provenance-bound and
    preserves the unrounded anchor; no trend interpretation is performed.
"""