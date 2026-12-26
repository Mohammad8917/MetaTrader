"""Coordinates the application lifecycle of an approved terminal session.

Single responsibility:
    Coordinate readiness and shutdown of a terminal session needed by a
    user-requested workflow while delegating process and window mechanics
    to platform-specific ports.

Owns:
    - Checking configured terminal-session prerequisites.
    - Requesting session discovery/readiness and validating target identity.
    - Coordinating bounded startup/readiness waits when startup is permitted;
      the approved future `ports/process_port.py` contract is the designated
      launch boundary but is not yet implemented; terminal/desktop ports
      provide independent readiness evidence.
    - Ensuring the target session is ready before chart workflows proceed.
    - Coordinating orderly shutdown/cleanup of resources owned by the
      application operation.

Does not own:
    - OS process creation, executable invocation, window enumeration,
      focus activation, maximization, or screenshot capture.
    - Chart navigation, chart analysis, drawing, or chart-object ownership.
    - Terminal internals, undocumented IPC, MetaTrader Python API, MQL5
      bridge control, or broker connectivity.
    - User account authentication or any trading/order action.

Inputs:
    An explicit session request, approved terminal configuration, platform
    capability declarations, operation deadline/cancellation context, the
    future process-launch port once implemented and permitted, and the
    terminal/desktop observation port interfaces.

Outputs:
    A typed session state/result with target identity, readiness evidence,
    capability availability, and explicit failure/timeout/cancellation
    status. A launched process alone does not mean the chart is ready.

Dependencies:
    May coordinate the approved future process-launch port once implemented,
    terminal-session and desktop-observation port interfaces, and
    application configuration contracts. Must not
    import concrete OS, desktop, MetaTrader, broker, or process-management
    adapters.

Reliability and security:
    Use bounded readiness waits and explicit executable policy. Do not
    launch arbitrary paths or construct shell commands. Verify the actual
    target window/session before input is permitted. Release only resources
    owned by this application.

Acceptance criteria:
    Session readiness is verified rather than inferred from process launch;
    unsupported platform capabilities are explicit; startup and shutdown
    are bounded and cancellable; no programmatic trading or hidden MT5
    control channel is introduced.
"""
