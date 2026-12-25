"""Classifies chart state from already validated visual observations.

Single responsibility:
    Apply domain chart-state policies to accepted observation envelopes and
    determine whether the chart state is suitable for a requested use case.

Owns:
    - Comparing successive accepted chart-state snapshots.
    - Classifying state changes and invalidation of prior chart assumptions.
    - Evaluating chart readiness from explicit freshness, identity,
      calibration and quality facts already present in the observation
      envelope.
    - Returning a typed state classification and reasons for not-ready
      outcomes.

Does not own:
    - Screenshot capture, frame quality measurement, OCR, object detection,
      scale extraction, or coordinate mapping.
    - Re-reading or independently re-validating the raw image.
    - Geometry calculations, object matching/reconciliation, drawing
      execution, or market analysis.
    - Operation-specific before/after invariant verification; the Domain
      visual_verifier owns those pure checks and Application drawing_workflow
      owns their orchestration.
    - Terminal process/window lifecycle, input dispatch, or persistence.
    - Any trading/order action.

Inputs:
    Accepted, provenance-bearing observation envelopes, prior state
    references where available, and the readiness requirements of the
    requesting workflow.

Outputs:
    A chart-state classification with state version, change/invalidation
    reasons, readiness decision, and references to the observations used.
    Missing or stale evidence produces not-ready/unknown, never assumed
    readiness.

Dependencies:
    May use pure domain chart-state/change-detection policies and declared
    observation contracts. Must not import concrete Vision, desktop,
    MetaTrader, broker, or storage adapters.

Ownership boundary:
    market_observation owns acquisition coordination and acceptance of
    individual visual observation envelopes. This workflow consumes those
    accepted envelopes and owns state comparison/readiness classification.
    It does not duplicate capture or observation-quality validation.

Acceptance criteria:
    Only accepted observations can update chart state; stale, mismatched,
    incomplete or uncertain evidence cannot establish readiness; state
    changes invalidate dependent assumptions; no UI or trading action occurs.
"""