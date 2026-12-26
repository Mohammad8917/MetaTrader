"""Contract boundary for observing an approved terminal session and UI state.

Single responsibility:
    Define platform-neutral terminal-session observations and the limited
    session-level UI capabilities required by application workflows.

Owns:
    - Contracts for target terminal identity, session readiness, lifecycle
      status, and declared UI capability availability.
    - Read-only status outcomes and explicit requests for supported,
      non-trading session operations where separately authorized.
    - Distinguishing process presence from a verified, usable target window
      and chart session.

Does not own:
    - Process launch request/result contracts; those belong to
      ports/process_port.py. This port does not implement process creation,
      executable invocation, OS handles, window enumeration/focus mechanics,
      or screenshot capture.
    - Mouse/keyboard mechanics; those belong to input_port.py.
    - Chart analysis, chart-object manipulation algorithms, or persistence.
    - MetaTrader Python API, MQL5 bridge, undocumented IPC, terminal
      scripting, or any order/account operation.

Capability restriction:
    Every operation must be explicitly enumerated and capability-checked.
    Unsupported actions must fail closed. No generic command, script,
    arbitrary method invocation, or opaque terminal-control channel may be
    exposed. Trading/order operations are categorically outside this port.

Inputs and outputs:
    Requests carry target identity, authorization, deadlines, and
    cancellation context. Results distinguish ready, not-ready, missing,
    inaccessible, unsupported, failed, and cancelled states, with evidence
    sufficient for the caller to decide whether to proceed.

Dependencies:
    May use neutral terminal/session contracts only. Must not import concrete
    MetaTrader, OS, desktop, broker, or process-management packages.

Acceptance criteria:
    Session status is observable and explicit; capabilities are enumerated;
    process existence is not mistaken for readiness; no hidden MT5 bridge or
    trading operation can be expressed through this contract.
"""
