"""Unapproved placeholder boundary for MetaTrader market-data acquisition.

Status:
    No acquisition source or implementation is approved by this module.
    This file MUST NOT be treated as evidence that market data can currently
    be read from MetaTrader or that a supported adapter exists.

Architectural restriction:
    The project is visual-only for terminal observation and interaction.
    This module MUST NOT use the MetaTrader Python package, MQL5 integration,
    Expert Advisor/script bridge, terminal memory, undocumented IPC, private
    process interfaces, or any other hidden/non-visual channel to obtain
    prices, candles, ticks, account data, chart objects or terminal state.

Permitted future scope:
    Only a separately approved, documented and verified source may be
    considered. A visible-screen implementation belongs to the designated
    Vision/observation path rather than a hidden market-data reader. Any
    genuinely external read-only source requires explicit requirements,
    licensing, security, provenance, freshness and platform review before
    an adapter can be designed.

Does not own:
    - Market-data contracts or Application ports.
    - Temporal semantics, candle invariants, freshness or session policy.
    - OCR, screenshot capture, chart interpretation or timeframe switching.
    - Analysis, trading recommendations, account access or order operations.

Acceptance gate:
    Keep this adapter unavailable until the source and its visual-only
    compatibility are explicitly approved. Unknown or unavailable data must
    remain unknown; no synthetic or inferred values may be presented as
    observed market facts.
"""
