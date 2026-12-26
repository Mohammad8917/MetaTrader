"""Observe symbol specification fields from visible MetaTrader UI only.

Single responsibility:
    Extract symbol-specific properties from an explicitly visible
    MetaTrader symbol-specification panel/dialog and normalize them into
    neutral instrument metadata with visual provenance.

Owns:
    - Reading only fields actually visible in the supplied frame.
    - Preserving field labels, raw text, pixel bounds, confidence, frame
      identity and capture timestamp.
    - Returning partial/unknown results when fields are absent, clipped or
      unreadable; never deriving precision from appearance alone.

Does not own:
    - Hidden MetaTrader APIs, MQL5 bridges, terminal memory or IPC.
    - Generic external metadata acquisition; broker instrument_specification
      reader owns approved external/configured metadata.
    - Opening dialogs, navigating menus or dispatching mouse/keyboard input.
    - Broker-specific restrictions, chart analysis or order operations.

Dependencies:
    Shared visual-frame and typed Vision observation contracts, neutral
    instrument metadata contracts and explicit mapping rules only.

Acceptance:
    Each extracted fact is traceable to visible UI evidence; raw and
    normalized values remain distinguishable; uncertainty is explicit;
    no hidden terminal channel or UI side effect is possible.
"""