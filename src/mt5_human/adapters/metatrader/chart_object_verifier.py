"""Consolidation candidate; no independent verification responsibility.

Semantic and geometric verification belongs to
domain/charts/lifecycle/drawing_verification.py, using normalized visual
observations. Application drawing_workflow owns the verification lifecycle
and outcome. This module must not introduce a second verifier, inspect
terminal internals, or treat successful input dispatch as proof of drawing.

Before removal or repurposing, inspect imports, tests and external references.
Any genuinely distinct adapter translation must remain mechanical and must
not make acceptance or reconciliation decisions.
"""