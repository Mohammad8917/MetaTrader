"""Immutable, timestamped domain snapshot of an observed chart state.

Single responsibility:
    Represent a validated chart-state snapshot and its provenance, freshness,
    version, and readiness facts.

Owns:
    - Association with chart identity and normalized layout/viewport context.
    - Observation timestamp, source/frame reference, and version metadata.
    - Explicit completeness, freshness, and readiness status.
    - Invariants preventing incomplete or stale data from being represented
      as fully ready.

Does not own:
    - Screenshot capture, terminal polling, UI actions, or state mutation.
    - Detecting layout/viewport from pixels or interpreting market structure.
    - Persistence, workflow orchestration, or implicit refresh.

Inputs/outputs:
    Validated chart identity, observation metadata, layout/viewport values,
    and quality status in; immutable chart-state snapshot or validation
    failure out.

Dependencies:
    Chart identity, layout, viewport, and neutral observation value objects.

Acceptance criteria:
    Stale or incomplete state cannot be represented as ready; timestamps are
    timezone-aware; source and version provenance are retained.
"""
