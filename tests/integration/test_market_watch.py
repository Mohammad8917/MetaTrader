"""Integration-test boundary for visible Market Watch panel observation.

Planned assertions:
- Only rows/cells visible in the supplied MetaTrader frame are extracted.
- Every value retains frame identity, capture time, cell bounds and confidence.
- Clipped, stale, partial or unreadable values remain explicit.
- No hidden MT5 API, MQL5 bridge, terminal memory or IPC is used.
- UI navigation and input dispatch are outside the reader.

A typed row contract and Application consumer must be approved before
integration behavior is implemented. This file currently defines scope only.
"""