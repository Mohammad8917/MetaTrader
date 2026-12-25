"""Geometry for vertical time-aligned chart markers and lines.

Single responsibility:
    Define a vertical line at one explicit timestamp across a declared
    price extent or supported full-height chart extent.

Owns:
    - Single-time anchor semantics and optional finite price-bound semantics.
    - Vertical orientation invariant in price/time coordinate space.
    - Validation of timezone-aware timestamps and explicit extent metadata.
    - Distinguishing finite vertical segments from full-height time markers.

Does not own:
    - Horizontal price levels, arbitrary lines, rays, or trendlines.
    - Detecting sessions/events/news or assigning market significance to time.
    - Choosing timestamps from market data or making trading recommendations.
    - Screen-height calculations, toolbar interaction, rendering,
      screenshot verification, MT5 constants, or persistence.

Inputs/outputs:
    Explicit timezone-aware timestamp, optional price extent, and chart
    context in; immutable vertical-line specification or typed validation
    failure out.

Dependencies:
    Drawing specifications, price/time coordinate values, and shared
    geometry constraints only.

Acceptance criteria:
    Timezone and extent are explicit; naive timestamps and invalid bounds are
    rejected; no event or market meaning is inferred from the marker.
"""