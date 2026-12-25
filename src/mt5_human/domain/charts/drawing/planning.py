"""Side-effect-free drawing plan model and planner rules.

Project: MetaTrader; version: 0.1.0; Python: 3.13–3.15 plus later verified stable releases; author: mohamad hasanzadeh; repository: https://github.com/Mohammad8917/MetaTrader.

Single responsibility:
    Convert an already validated drawing intent into an ordered, inspectable
    plan containing operation steps, preconditions, expected postconditions,
    and the evidence requirements for later verification.

Owns:
    - Immutable plan and step descriptions with stable operation identity.
    - Preconditions for target chart, current state, calibration version,
      object identity/ownership, and declared tool capability.
    - Explicit create/update/delete intent representation and expected
      postconditions, without executing any of them.
    - Deterministic plan validation and dependency ordering.

Does not own:
    - Choosing a tool or anchors from market data; analysis/intent providers
      supply an explicit user-approved intent.
    - Mouse/keyboard execution, screenshots, terminal access, retries,
      recovery orchestration, persistence, or order execution.
    - Claiming a planned action has occurred or is verified.

Dependencies:
    Domain drawing specifications, geometry, lifecycle and ownership
    policies only. No Application, adapter, Vision, storage, or MT5 imports.

Acceptance criteria:
    Plans are deterministic, inspectable, target-bound, and contain explicit
    pre/postconditions; no plan step can express a trading/order operation.
"""