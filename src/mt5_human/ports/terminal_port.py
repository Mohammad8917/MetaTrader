"""Application-facing Port for approved terminal-session observations.

Sole responsibility:
    Declare callable Protocol operations for observing terminal identity,
    session state and explicitly enumerated non-trading capabilities.

Owns:
    - The narrow callable capability surface and adapter conformance rules.
    - Explicit ready/not-ready/missing/inaccessible/unsupported outcomes.

Does not own:
    - Terminal/session request, result or status schemas; these belong to
      the future contracts/terminal.py Contract, which is not yet materialized.
    - Process launch; that uses its separately approved process Port boundary.
    - Mouse/keyboard mechanics, chart analysis or persistence.
    - MetaTrader Python API, MQL5 bridge, undocumented IPC, scripting,
      account operations or trading/order actions.

Boundary:
    Protocol methods consume and return canonical terminal Contract values
    when that Contract is implemented. Do not define terminal data classes
    or status enums in this Port. Process presence is not session readiness.

Dependencies:
    Neutral identifiers and approved Contract types only; no concrete
    MetaTrader, OS, desktop, broker or process-management packages.

Acceptance criteria:
    Capabilities are explicitly enumerated and fail closed; no generic
    command or hidden terminal-control channel is expressible here.
"""