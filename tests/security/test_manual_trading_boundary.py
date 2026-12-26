"""Security-test boundary for the mandatory manual-only trading invariant.

Planned assertions:
- No automated order submission, modification or closure interface exists.
- No broker SDK, MT5 Python API, MQL5 bridge or hidden order channel is used.
- Visual interaction allowlists deny trading shortcuts.
- User authorization cannot override the categorical manual-only prohibition.
- Architecture/import checks enforce the canonical safety owners.

This file currently defines test scope only; no security tests are implemented.
"""