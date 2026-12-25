"""Completeness and value-validity assessment for supplied market data.

Single responsibility:
    Assess whether a supplied batch contains sufficient, structurally valid
    values for its declared scope, without acquiring or repairing the data.

Owns:
    - Completeness and missing-field assessment against explicit expectations.
    - Value-level validity and explicit partial/invalid classifications.
    - Preservation of missing, malformed and unsupported observations.

Does not own:
    - Timestamp-age or staleness classification; data_freshness.py owns it.
    - Cross-record ordering/sequence integrity; data_integrity.py owns it.
    - Acquisition, interpolation, synthesis or silent repair of missing data.
    - Market analysis, session-calendar evaluation or persistence.

Acceptance criteria:
    Every quality result preserves the evaluated scope and source provenance;
    missing and invalid values remain distinguishable; freshness is delegated
    to the canonical freshness policy; no unavailable value is fabricated.
"""
