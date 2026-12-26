"""Point-in-time aggregate of validated market facts and classified regime.

Sole responsibility:
    Assemble a coherent, time-bounded snapshot from already validated
    instrument, price, timeframe, specialist-finding and regime records.

Owns:
    - Consistent aggregation and shared identity/time/provenance references.
    - Explicit representation of missing, stale, partial or conflicting inputs.

Does not own:
    - Specialist calculations or final market-regime classification.
    - Reclassification, acquisition, persistence or workflow orchestration.

Boundary:
    market_regime.py supplies the classified regime; this module only
    assembles it with the other validated facts. It must not issue or
    overwrite a regime label.

Status:
    This is an ownership declaration, not an implemented snapshot builder.
"""
