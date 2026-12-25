"""Fibonacci retracement geometry and ratio-parameter validation.

Single responsibility:
    Define retracement levels between two user-supplied price/time anchors
    using an explicit, versioned set of Fibonacci ratios.

Owns:
    - Canonical ratio values and optional user-configured ratio sets.
    - Direction-independent anchor semantics and retracement level calculation.
    - Validation of ratio uniqueness, finite values, permitted ranges, and
      exact price quantization using supplied instrument tick-size semantics.
    - Stable identity and ordering of generated retracement levels.

Does not own:
    - Fibonacci extensions beyond the two-anchor retracement scope; those
      belong to fibonacci_extensions.py.
    - Choosing swing highs/lows, trend interpretation, support/resistance
      claims, target prediction, or trading recommendations.
    - Drawing UI execution, label rendering, or MT5 object constants.

Inputs/outputs:
    Two explicit price/time anchors, ratio profile, and instrument precision
    in; immutable level specifications with provenance or typed validation
    failure out. Missing anchors or invalid tick size are not inferred.

Dependencies:
    Drawing specifications, price/time coordinate values, and instrument
    constraints only.

Acceptance criteria:
    Ratios are explicit and reproducible; reversed anchor direction is handled
    by a declared convention; price rounding follows tick size, never binary
    float assumptions; no market signal is generated.
"""