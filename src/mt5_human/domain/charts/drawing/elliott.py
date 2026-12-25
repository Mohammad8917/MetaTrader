"""Structural geometry and annotation rules for Elliott wave drawings.

Single responsibility:
    Model user-specified Elliott wave point sequences and their structural
    relationships as chart annotations, without interpreting market direction.

Owns:
    - Wave-point identity, sequence order, labels, and parent/child degree
      relationships where explicitly supported.
    - User-declared impulse/corrective structure annotations and their
      required anchor/label cardinality.
    - Optional geometric consistency checks for declared wave relationships,
      with explicit tolerances and indeterminate outcomes.
    - Preservation of the user's chosen labels and sequence; no auto-relabeling.

Does not own:
    - Detecting or predicting Elliott waves from market data.
    - Deciding whether a count is correct, forecasting targets, or generating
      entry/exit recommendations.
    - Fibonacci calculations (fibonacci.py owns those reusable ratios).
    - Selecting points from candles, toolbar interaction, rendering, or storage.

Inputs/outputs:
    Explicit user-defined ordered anchors, labels, degree metadata, and
    validation policy in; immutable wave-annotation structure or typed
    structural violations out.

Dependencies:
    Drawing specifications, chart coordinates, labels, and shared constraints.
    No market-data feed, analysis engine, Vision, UI, or MT5 SDK imports.

Acceptance criteria:
    Point order and labels remain explicit; invalid sequences are rejected or
    marked indeterminate, never silently rewritten; no predictive/trading
    conclusion is produced.
"""