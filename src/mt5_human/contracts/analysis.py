"""Boundary schemas for validated market-analysis findings.

Single responsibility:
    Define typed, versionable data shapes for analysis requests and findings
    exchanged between analysis capabilities and their consumers.

Owns:
    - Finding identity, category, timeframe, confidence, provenance and
      evidence references.
    - Explicit result states for complete, partial, insufficient,
      contradictory and unsupported analysis.
    - Stable boundary representations for multi-timeframe result exchange.

Does not own:
    - Market-analysis formulas, timeframe alignment or conflict-resolution
      policy; those belong to focused Domain owners.
    - General analysis workflow orchestration, acquisition, persistence,
      recommendations or order execution.
    - UI rendering or platform-specific data types.

Dependencies:
    Neutral identifiers, temporal metadata and platform-neutral contract
    primitives. Avoid importing concrete Domain implementation classes or
    adapters; mapping/validation belongs at the designated boundary.

Acceptance criteria:
    Confidence is bounded and defined; every finding is traceable to inputs;
    partial and conflicting evidence remain explicit; schemas do not encode
    executable trading actions.
"""