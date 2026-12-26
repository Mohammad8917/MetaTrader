"""Extract only visible Market Watch rows from a visual frame.

Single responsibility:
    Interpret the already-visible MetaTrader Market Watch panel/table and
    translate its observed rows/cells into neutral, provenance-bearing
    visual observations.

Owns:
    - Identifying the visible panel region within an accepted frame.
    - Extracting visible symbol labels and displayed fields such as bid, ask
      or change only when legible in that frame.
    - Preserving per-cell bounds, confidence, frame identity, capture time,
      clipping, partial and unreadable states.

Does not own:
    - Market-data acquisition or authoritative quotes; OCR text is visual
      evidence and may be stale, rounded or clipped.
    - Hidden terminal APIs, MQL5, memory/IPC, broker connections or feeds.
    - Chart capture, generic OCR algorithms, market analysis or symbol rules.
    - UI navigation, selection changes or input dispatch.

Dependencies:
    Shared visual-frame and typed Vision observation contracts, plus neutral
    Market Watch row/result contracts when approved. No second capture Port.

Implementation gate:
    A dedicated Application use case and typed row contract must be approved
    before implementation. Until then this module is a reserved adapter
    responsibility, not an available feature.

Acceptance:
    Every value traces to a visible frame/cell; uncertainty is explicit;
    unreadable values remain unknown; no hidden data source is reachable.
"""