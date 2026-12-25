"""Platform-neutral contracts for authorized visual input dispatch.

Sole responsibility:
    Define typed commands and results for requesting bounded mouse and
    keyboard actions through platform-specific input adapters.

Owns:
    - Input command intent, target identity and coordinate-frame reference.
    - Deadlines, cancellation identifiers and action correlation identifiers.
    - Dispatch result states including accepted-for-dispatch, completed,
      rejected, timed-out, cancelled, partially-executed and unknown.
    - Explicit held-input/release-state reporting where applicable.

Does not own:
    - Drawing plans, chart-object snapshots, geometry or pixel-to-price/time
      transformation.
    - Image observations, OCR, visual interpretation or semantic drawing
      verification.
    - Permission policy, toolbar navigation, action sequencing or workflow
      orchestration.
    - OS/vendor input APIs, concrete adapters, persistence or trading APIs.

Inputs and outputs:
    Commands are platform-neutral and bounded. Results report only what the
    adapter can establish about input dispatch/execution and release state.
    A successful dispatch result is not proof that the intended chart object
    was created or that its geometry is correct.

Dependencies:
    May use neutral primitive types and shared identity/time value objects.
    Must not import concrete desktop, Android, MetaTrader, Vision-library,
    or storage implementations.

Non-duplication:
    chart_objects.py owns chart-object observation/intention data.
    drawing_plan.py owns validated drawing-plan request/result contracts.
    This module owns only the input-dispatch boundary. It must not redefine
    either chart-object semantics or drawing-plan semantics.

Acceptance criteria:
    Unsupported actions are explicit; commands are bounded and correlated;
    uncertainty and partial execution are representable; no trading action
    is expressible through this contract.
"""