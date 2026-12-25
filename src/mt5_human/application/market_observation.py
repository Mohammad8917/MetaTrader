"""Coordinates acquisition and validation of observations visible on a chart.

Single responsibility:
    Obtain a coherent, time-bounded observation of the currently identified
    chart and coordinate its validation before it is consumed by analysis
    or verification workflows.

Owns:
    - Requesting a chart/terminal identity and a current visual frame through
      declared observation ports.
    - Coordinating frame freshness, completeness, and capture metadata
      checks.
    - Requesting vision components to extract observations from the frame.
    - Rejecting stale, partial, mismatched, or low-confidence observations
      according to declared acceptance policies.
    - Associating accepted observations with timestamps, chart identity,
      calibration/version references, and evidence references.

Does not own:
    - Screen capture implementation, window enumeration, focus management,
      mouse/keyboard control, or terminal process launch.
    - OCR, image segmentation, object detection, coordinate transforms, or
      chart interpretation algorithms.
    - Market trend, support/resistance, liquidity, or pattern conclusions.
    - Direct MetaTrader Python API, MQL5 bridge, terminal memory access,
      undocumented IPC, or broker order interfaces.

Inputs:
    An explicit observation request, target chart identity, operation
    deadline/cancellation context, and visual-observation port interfaces.
    Any non-visual market-data source is out of scope unless separately
    approved and specified by the canonical requirements.

Outputs:
    A validated observation envelope with source/frame identity,
    observation time, freshness and quality status, calibration reference,
    and evidence linkage. Rejected observations carry a reason and are not
    passed onward as valid market facts.

Dependencies:
    May coordinate vision interfaces, domain observation contracts, and
    declared visual-observation ports. Must not import concrete desktop,
    MetaTrader, broker, OCR, or image-processing adapters.

Reliability and security:
    Apply bounded capture deadlines and cancellation. Never silently replace
    missing visual facts with inferred or external values. Avoid logging
    account-sensitive screen content; evidence handling follows the
    security and retention policies owned by their canonical standards.

Acceptance criteria:
    Every accepted observation is traceable to a specific visual frame and
    chart identity; stale or incomplete frames are rejected; no hidden
    programmatic MT5 data/control path is used; interpretation remains
    outside this module.
"""
