"""Semantic drawing-tool selection and side-effect-free drawing-plan rules.

Sole responsibility:
    Map an eligible, validated finding/drawing intent and accepted market
    context to one canonical Domain drawing-tool ID, then compile the
    corresponding inspectable, side-effect-free drawing plan.

Owns:
    - The semantic eligibility/ranking/tie-break policy from GAP-DRAW-04.
    - Explicit no-draw and abstention outcomes for insufficient, stale,
      contradictory or unsupported analytical evidence.
    - Canonical tool identity and traceable finding/context rationale in the plan.
    - Plan structure, preconditions, expected postconditions and evidence needs.

Does not own:
    - Specialist analysis formulas or final market-regime classification.
    - Tool geometry formulas or anchor construction owned by drawing families.
    - Platform/build capability evidence, UI selection, modifier-key timing,
      interaction sequencing, input dispatch, object matching or lifecycle
      permission.
    - Screenshots, terminal access, persistence or order execution.

Boundary:
    constraints.py validates intent/plan invariants; specifications.py and
    drawing-family modules define tool semantics; the catalog composes
    canonical definitions; analytical_tool_adapter.py reports build-specific
    capabilities; tool_selector.py resolves the already selected canonical ID.

Status:
    This file currently contains documentation only. GAP-DRAW-04 remains OPEN;
    no executable selection policy is claimed.
"""
