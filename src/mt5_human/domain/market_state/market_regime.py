"""Canonical market-regime model and sole final classification owner.

Sole responsibility:
    Define the regime vocabulary/invariants and classify a time-bounded
    market regime from validated, provenance-bearing specialist findings.

Consumes:
    Independent findings from trend, market structure, volatility, momentum
    and other approved specialists, together with explicit freshness,
    completeness, conflict and uncertainty states.

Owns:
    - Final regime labels and their semantic definitions.
    - Regime transition/unknown states and classification policy.
    - Classification provenance and the time interval to which a result applies.

Does not own:
    - Specialist indicators, feature calculations or source-analysis formulas.
    - Market-data acquisition, snapshot aggregation or workflow orchestration.
    - Drawing-tool selection, forecasts, trading instructions or order actions.

Boundary:
    Specialists produce findings; this module classifies the regime;
    market_snapshot.py assembles the already classified result;
    analysis_engine.py coordinates execution only.

Status:
    This is an ownership declaration. No executable classifier or validation
    evidence is present in this file; GAP-ANA-05 remains OPEN.
"""
