"""Component-test boundary for deterministic duplicate chart-object grouping.

Planned assertions:
- Identical normalized inputs produce identical duplicate groups.
- Stable identity and explicit semantic/geometric tolerances are respected.
- Ambiguous groups remain ambiguous; no candidate is selected destructively.
- Matching consumes groups without treating similarity as ownership.
- No image I/O, persistence or mutation occurs in the Domain helper.

This file currently defines test scope only; no tests are implemented.
"""