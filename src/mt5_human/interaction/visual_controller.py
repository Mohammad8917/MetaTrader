"""Sole coordinator and executor of serialized visual input transactions.

Single responsibility:
    Execute approved interaction action sequences through injected input
    and target-observation ports while enforcing transaction-level safety.

Owns:
    - Exclusive/serialized ownership of the input channel.
    - Rechecking target-window/chart identity, focus and coordinate-frame
      freshness immediately before dispatch.
    - Enforcing deadlines, cancellation and bounded command sequencing.
    - Dispatching typed commands through the input port.
    - Ensuring held inputs are released on completion, cancellation or
      failure where the platform supports release.
    - Returning correlated dispatch receipts and explicit partial/unknown
      outcomes; invoking action_verification for receipt consistency.

Does not own:
    - User authorization, drawing geometry, tool capability truth,
      toolbar detection, chart-object observation, semantic verification,
      reconciliation, or application-level recovery decisions.
    - Concrete OS APIs or direct MT5/broker access.

Boundary:
    All interaction sequence executors delegate actual dispatch here.
    Platform adapters own low-level OS input and report what they can
    establish. An uncertain input state blocks subsequent transactions
    until Application coordinates fresh observation and reconciliation.
"""