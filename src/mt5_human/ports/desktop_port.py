"""Desktop Port for target discovery, window identity, focus and geometry.

Sole responsibility:
    Declare callable Protocols for discovering desktop targets and observing
    target-window identity, focus state and geometry.

Owns:
    - The narrow callable capability surface and adapter conformance rules.
    - Explicit not-found, inaccessible, unsupported, partial and failed outcomes.

Does not own:
    - Request/result data schemas; methods use existing neutral identifiers
      and approved shared values. Do not create a generic desktop Contract
      merely to mirror each Protocol method.
    - Shared visual-frame metadata/payload; these belong to the existing
      contracts/visual_frame.py Contract and the approved visual-observation Port.
    - Windows/Linux/Android APIs, native handles, screenshot libraries,
      window enumeration implementations or process launching.
    - Mouse/keyboard dispatch, OCR, image interpretation or chart geometry.
    - MetaTrader APIs, MQL5 bridges, broker connections or trading actions.

Boundary:
    Desktop target observation is distinct from shared frame acquisition.
    Results describe only target, focus and geometry facts; missing evidence
    must remain explicit and must not be fabricated.

Dependencies:
    Existing neutral desktop-target identifiers only. No concrete platform,
    GUI, Vision or MetaTrader package.

Acceptance criteria:
    Application can request target/focus/geometry observations without
    importing OS APIs; no frame-capture, input or trading side effect exists.
"""