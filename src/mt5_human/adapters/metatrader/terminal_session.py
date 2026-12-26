"""MetaTrader adapter for read-only terminal-session observations.

Sole responsibility:
    Observe and normalize terminal-specific session facts from approved,
    visible and documented observation mechanisms.

Owns:
    - Mapping platform observations into canonical terminal-session data.
    - Preserving target identity, source provenance and unknown/unsupported
      states without inferring readiness from process presence alone.

Does not own:
    - Application readiness, lifecycle orchestration, reconnection policy,
      retry sequencing or recovery; application/terminal_lifecycle.py owns
      those workflows.
    - Process creation, desktop window mechanics or screenshot capture.
    - Hidden MT5 APIs, MQL5 bridges, terminal memory/IPC, scripting,
      account access or trading/order operations.

Boundary:
    This adapter reports terminal observations only. Application evaluates
    readiness and coordinates bounded recovery through declared Ports.

Status:
    This file currently contains documentation only; no terminal-session
    observation or runtime capability is implemented or verified.
"""