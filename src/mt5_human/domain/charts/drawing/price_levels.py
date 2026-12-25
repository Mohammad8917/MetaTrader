"""Grouped horizontal price-level specifications and level-set invariants.

Single responsibility:
    Represent an explicitly supplied collection of discrete price levels,
    including their stable ordering, identity, and optional labels.

Owns:
    - Individual level values and grouping into a named level set.
    - Ordering, duplicate detection, minimum separation where explicitly
      configured, and instrument tick-size validation.
    - Optional semantic tags supplied by the user without interpreting them.
    - Relationship to a horizontal-line primitive for eventual rendering.

Does not own:
    - Single-line horizontal geometry (horizontal_lines.py owns that).
    - Discovering support/resistance, pivots, supply/demand, entries, stops,
      targets, or any market-derived level.
    - Calculating Fibonacci levels; fibonacci.py owns those formulas.
    - Rendering, UI execution, screenshot verification, or persistence.

Inputs/outputs:
    Explicit level values, instrument precision, optional labels/tags and
    grouping identity in; immutable ordered level-set specification or typed
    validation failure out.

Dependencies:
    Horizontal-line primitives, drawing specifications, labels, and
    instrument constraints only.

Acceptance criteria:
    Every level is explicit and tick-valid; duplicate/near-duplicate policy
    is declared rather than guessed; grouping never implies market meaning.
"""