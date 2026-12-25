"""Application-facing protocol for dispatching visual input commands.

Sole responsibility:
    Declare the port/protocol through which Application and Interaction
    request supported mouse/keyboard input from a platform adapter.

Owns:
    - The callable capability surface and dependency-inversion boundary.
    - Which operations an adapter must implement and how unsupported
      capabilities are exposed.
    - The adapter conformance obligations for target binding, bounded
      execution, cancellation and serialized input ownership.

Does not own:
    - Command/result data structures or status enumerations; contracts/
      interaction.py is their single canonical owner.
    - OS-specific APIs, device drivers, coordinate transformations, chart
      geometry, toolbar discovery or drawing semantics.
    - Workflow sequencing, retries, recovery decisions or visual/semantic
      success verification.
    - Arbitrary command execution, terminal scripting, MT5 APIs, MQL5
      bridges or trading/order operations.

Boundary:
    Protocol methods consume and return the exact typed values defined by
    contracts/interaction.py. Do not redeclare structurally similar request
    or result classes here. Adapters implement this port and report only
    what they can establish about dispatch and input-release state.

Safety:
    Requests are target-bound and carry freshness/calibration context,
    authorization, deadline and cancellation. Stale coordinates and
    mismatched target identities are rejected. A dispatch acknowledgement
    is not proof of the intended chart state.

Acceptance criteria:
    One canonical command/result schema exists; the port exposes only
    allowlisted non-trading capabilities; unknown outcomes remain explicit;
    no concrete platform dependency leaks inward.
"""