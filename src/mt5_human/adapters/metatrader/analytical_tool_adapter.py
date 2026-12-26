"""Build-specific, per-operation MetaTrader drawing-capability evidence adapter.

Sole responsibility:
    Map canonical Domain tool IDs and operation IDs to exact MetaTrader
    platform/client-build capability records, and assemble evidence-backed
    dispositions in the neutral contracts/drawing_capabilities.py schema.

Owns:
    - Build/profile-specific visible-control mappings and localized UI labels.
    - Evidence references for visible availability, canonical mapping,
      activation and independent operation-specific read-back.
    - Separate create, select, edit and delete capability dispositions.
    - Explicit SUPPORTED, UNSUPPORTED, NOT APPLICABLE and UNVERIFIED outcomes.

Consumes:
    Frame-bound toolbar observations and correlated interaction/read-back
    evidence from their existing producers. It does not own those producers'
    detection or dispatch algorithms.

Does not own:
    - Market-aware semantic drawing-tool choice or Domain geometry.
    - Toolbar pixel detection, UI navigation, activation or input dispatch.
    - Object identity, ownership, lifecycle permission or semantic verification.
    - Hidden MT5 APIs, MQL5 bridges, terminal memory/IPC or trading operations.

Boundary:
    Domain planning chooses the canonical tool; this adapter assembles
    platform evidence; tool_selector.py matches only a current SUPPORTED
    operation descriptor. The catalog alone never proves runtime support.

Status:
    This file currently contains documentation only. The capability Contract
    is a future approved boundary; GAP-DRAW-01 remains IN REVIEW.
"""
