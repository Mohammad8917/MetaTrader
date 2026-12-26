"""Normalize explicitly supplied or approved market-session calendars.

Single responsibility:
    Acquire/translate authorized calendar interval data into neutral,
    source-labelled inputs for the Domain market-session models.

Owns:
    - Mapping calendar identity, timezone, regular/extended intervals,
      holidays and exceptional closures from an approved source.
    - Preserving source provenance, effective dates, version/as-of and
      coverage gaps.
    - Returning explicit unavailable, stale, incomplete and failed states.

Does not own:
    - Session membership or daylight-saving semantics; Domain
      market_data/market_session.py owns interpretation.
    - Instrument-specific schedule/exception policy; Domain
      instruments/trading_session.py owns that model.
    - Clock access, waiting, scheduling, broker login or order timing.
    - Hidden MT5 APIs, MQL5, terminal memory/IPC or undocumented protocols.

Source gate:
    Accept only explicit user-supplied calendar data or a separately
    approved read-only calendar source. No provider is approved here.

Acceptance:
    Timezone/calendar identity and coverage are explicit; missing intervals
    are not synthesized; all results retain provenance and freshness.
"""