"""Axis-aligned rectangular chart regions and price/time zone geometry.

Single responsibility:
    Define rectangular regions from explicit opposing price/time boundaries
    or a declared anchor convention.

Owns:
    - Rectangle corner roles, normalized bounds, and price/time extent.
    - Validation of non-zero width/height, corner ordering, and coordinate
      space consistency.
    - Explicit boundary inclusion and optional fill/outline semantic metadata.
    - Zone identity independent of rendered pixels.

Does not own:
    - Interpreting a rectangle as supply/demand, support/resistance, risk,
      entry, stop, target, or a trading zone.
    - Detecting region boundaries from screenshots or selecting anchors.
    - Arbitrary polygons (shapes.py owns those) or ellipse geometry.
    - UI drawing, pixel rendering, screenshot verification, or persistence.

Inputs/outputs:
    Two or more explicitly-role-labelled chart-coordinate corners and
    parameters in; immutable normalized rectangle geometry or typed failure.

Dependencies:
    Drawing specifications, coordinate values, and shared geometry constraints.

Acceptance criteria:
    Inverted/degenerate bounds are handled by a declared normalization policy;
    coordinate units remain explicit; no market meaning is inferred.
"""