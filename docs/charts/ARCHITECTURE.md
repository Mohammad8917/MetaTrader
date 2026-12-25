# Chart Architecture

- Project: MetaTrader
- Document version: 0.1.0
- Python target: 3.13, 3.14 and 3.15; later stable releases only after compatibility verification.
- Author: mohamad hasanzadeh
- Repository: https://github.com/Mohammad8917/MetaTrader

## Objective
Build a visual-only, verifiable MT5 chart understanding and drawing subsystem. It may observe charts and operate drawing tools through approved visual interaction. It must never submit, modify or close trading orders.

## Ownership
- Domain: chart identity/state, geometry semantics, drawing specifications/constraints and lifecycle policy.
- Application: workflow orchestration only.
- Contracts: typed ports and boundary request/result models.
- Vision: screenshot observations with explicit confidence and uncertainty.
- MT5 adapters: terminal-specific chart/object observations through approved non-trading interfaces.
- Interaction: mouse/keyboard actions after policy checks.
- Storage: evidence and state persistence; it does not decide what to draw.

## Non-negotiable boundaries
1. Domain imports no GUI, OS, MT5 or storage implementation.
2. Vision reports observations, never fabricated certainty.
3. Coordinate transforms become stale when source layout/scale changes.
4. Drawing plans are inspectable and side-effect-free before execution.
5. Unknown/user-owned objects are protected from destructive changes.
6. Every executed drawing operation requires post-action verification.
7. Uncertain state blocks unsafe interaction.
8. No chart module exposes order execution.

## Quality
Complete typing, Mypy strict, Ruff, explicit errors, deterministic tests, finite numeric values, explicit units and timezone-aware timestamps are required.

## Python compatibility
Python 3.13–3.15 are target series. A later stable release is supported only after runtime dependencies, tooling and the full test suite pass. Python 3.12 is outside policy.
