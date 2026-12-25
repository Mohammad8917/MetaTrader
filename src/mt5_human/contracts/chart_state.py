"""Boundary data schemas for validated chart-state exchange.

Single responsibility:
    Define platform-neutral data shapes used to exchange validated chart
    snapshots and chart-state classification results across architectural
    boundaries.

Owns:
    - Boundary field definitions for chart identity references, observation
      provenance, freshness/completeness status and state-version references.
    - Explicit representations for changed, unchanged, not-ready, unknown,
      incomplete and unsupported outcomes where those cross the boundary.
    - Schema-level compatibility and validation requirements without
      reimplementing domain invariants.

Does not own:
    - Canonical chart-state models or readiness/change-detection policy;
      domain/charts/model/chart_state.py and focused Domain policies own those.
    - Observation acquisition, comparison orchestration or workflow decisions;
      application/market_observation.py and chart_state_workflow.py own them.
    - Callable Ports/Protocols, adapter implementations, persistence schemas,
      GUI types or MetaTrader-specific representations.

Dependencies:
    May use neutral contract primitives and stable platform-neutral
    identifiers. Mapping to and from Domain models is an explicit boundary
    responsibility; this module must not import concrete adapters or
    Application workflows.

Non-duplication:
    The Domain chart_state model is the canonical in-process domain model.
    This module defines only the external boundary representation. It must
    not redefine Domain invariants or declare observation/comparison methods.

Acceptance criteria:
    Boundary values preserve provenance and uncertainty; stale, incomplete
    or unknown state cannot be represented as ready by default; no workflow,
    I/O, adapter behavior or side effect is introduced.
"""
