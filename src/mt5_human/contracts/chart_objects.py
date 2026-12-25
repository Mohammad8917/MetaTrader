"""Platform-neutral data contracts for observed and intended chart objects.

Sole responsibility:
    Define the stable, typed boundary representations used to exchange
    chart-object identity, observed properties, ownership evidence and
    lifecycle status between Domain, Vision, Application and adapters.

Owns:
    - Data shape and semantic field definitions for chart-object snapshots.
    - Explicit identity, provenance, confidence and observation freshness
      fields where required by the boundary.
    - Distinct representations for observed facts and intended properties.
    - Explicit unknown, ambiguous, unsupported and incomplete states.

Does not own:
    - Geometry algorithms, tool-specific drawing formulas, matching,
      ownership policy, reconciliation, or verification decisions.
    - OCR, image recognition, pixel extraction, or screenshot acquisition.
    - MT5 object enums/API types, OS types, UI controls, or persistence
      schemas.
    - Drawing-plan orchestration or mouse/keyboard execution.

Inputs and outputs:
    Typed values cross layer boundaries without embedding executable
    behavior. Observed values must retain their source-frame and confidence
    provenance; intended values must remain distinguishable from observed
    facts. Unknown values must not be coerced into defaults that imply
    certainty.

Dependencies:
    May depend on platform-neutral Domain value objects when this does not
    create an inward dependency violation. Must not import concrete
    adapters, UI libraries, or storage implementations.

Non-duplication:
    drawing_plan.py owns request/result/protocol types for producing a
    validated drawing plan. This module owns chart-object data exchanged
    after or around observation and execution. It must not redefine plan
    semantics or duplicate the canonical drawing specification models.

Acceptance criteria:
    Contracts are typed, immutable where practical, serializable only
    through explicit boundary mapping, and preserve uncertainty/provenance.
    No algorithm or side effect is introduced.
"""