"""Coordinates acquisition of one provenance-bearing visual observation.

Single responsibility:
    Request a fresh visual frame and coordinate Vision extraction to produce
    one accepted or rejected observation envelope. It owns observation
    acquisition and envelope validity, not chart-state history or readiness.

Owns:
    - Requesting target chart/session identity and a current frame through
      declared visual-observation ports.
    - Coordinating frame identity, capture timestamp, dimensions,
      coordinate-frame metadata and freshness checks.
    - Invoking Vision interfaces to extract visual facts from that frame.
    - Applying the declared acceptance threshold to extraction quality,
      completeness, confidence and uncertainty.
    - Attaching frame, chart, calibration and evidence provenance to the
      resulting observation envelope.

Does not own:
    - Screen capture implementation, window enumeration, focus management,
      mouse/keyboard control, or terminal process launch.
    - OCR, image segmentation, object detection, scale extraction, or
      coordinate-mapping algorithms.
    - Comparing successive chart states or deciding workflow readiness.
    - Market analysis, drawing geometry, object matching, or reconciliation.
    - Direct MetaTrader Python API, MQL5 bridge, terminal memory access,
      undocumented IPC, or broker order interfaces.

Inputs:
    An explicit observation request, target chart/session identity,
    operation deadline/cancellation context, and the shared visual-frame
    acquisition Port. Vision results are supplied only through a separately
    approved callable boundary; that boundary is not yet defined.

Outputs:
    An accepted or rejected observation envelope with source-frame identity,
    capture time, freshness, quality/confidence, calibration reference and
    evidence linkage. Rejected observations include explicit reasons and
    cannot be consumed as accepted chart facts.

Dependencies:
    Consumes the shared contracts/visual_frame.py metadata through the
    visual-frame acquisition Port. The typed contracts/vision_observations.py
    values define the result schema, but no callable Vision Port is currently
    approved or implemented; define one shared boundary before executable
    orchestration. Do not import concrete desktop,
    MetaTrader, broker, OCR, or image-processing adapters.

Ownership boundary:
    This workflow validates one observation envelope. chart_state_workflow
    owns comparison across observations, state-change classification and
    readiness decisions. No second capture/quality-validation pipeline is
    permitted in chart_state_workflow.

Reliability and security:
    Apply bounded deadlines and cancellation. Never fill missing visual
    facts with guesses or hidden data sources. Evidence handling follows
    the canonical security and retention policies.

Acceptance criteria:
    Every accepted envelope traces to one specific frame and target chart;
    stale, incomplete, mismatched or low-quality frames are rejected;
    observation acquisition is visual-only; no chart-state history or
    trading/control capability is introduced.
"""