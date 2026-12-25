"""Domain identity and role model for chart subwindows.

Single responsibility:
    Represent a chart subwindow's logical identity, role, ordering, and
    association with its parent chart.

Owns:
    - Stable subwindow identifier and parent chart identity.
    - Declared role/type and ordering/index invariants.
    - Validation that subwindow identity is scoped to exactly one chart.

Does not own:
    - Detecting subwindows in screenshots or enumerating terminal windows.
    - Indicator calculations or interpretation of indicator values.
    - Coordinate interaction, terminal calls, or persistence.

Inputs/outputs:
    Parent chart identity, subwindow identifier, role, and order in;
    immutable validated subwindow model out.

Dependencies:
    Chart identity and neutral domain identifiers only.

Acceptance criteria:
    Every subwindow belongs to one chart and has a valid role/order;
    duplicate or cross-chart identity is rejected; no external I/O occurs.
"""
