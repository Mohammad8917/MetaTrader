"""Desktop-specific target discovery and window observation capabilities.

Single responsibility:
    Declare callable capabilities for discovering and identifying desktop
    targets and observing their focus state and geometry.

Owns:
    - Port Protocols and request/result boundaries for desktop target
      discovery, window identity, focus and geometry observation.
    - Explicit not-found, inaccessible, unsupported, partial and failed
      outcomes for those desktop-specific operations.
    - Deadline and cancellation requirements for each requested operation.

Does not own:
    - Cross-platform visual-frame acquisition; that belongs to
      ports/visual_observation_port.py.
    - Shared frame identity, dimensions, pixel format, color space, capture
      timestamps, crop/orientation or coordinate-frame schemas; those belong
      to contracts/visual_frame.py.
    - Windows/Linux/Android APIs, native handles, screenshot libraries,
      window enumeration implementations, or process launching.
    - Mouse/keyboard input dispatch; that belongs to input_port.py.
    - OCR, image interpretation, chart analysis, or coordinate semantics.
    - MetaTrader APIs, MQL5 bridges, broker connections, or trading actions.

Contract boundary:
    Requests identify the intended desktop target and carry bounded deadlines
    and cancellation where applicable. Results describe only desktop target,
    focus and geometry observations. Missing metadata or evidence must not
    be fabricated. Frame capture is requested through the shared visual
    observation port, not through this desktop-specific port.

Dependencies:
    May depend on neutral desktop-target identifiers only. It must not own
    or depend on the shared visual-frame acquisition contract.
    Must not import concrete platform, GUI, Vision or MetaTrader packages.

Security and reliability:
    Expose least-privilege observation capabilities. Do not return or log
    credentials or unnecessary account-sensitive screen content. Operations
    must be bounded and cancellable.

Acceptance criteria:
    Application code can request desktop target/focus/geometry observations
    without importing OS APIs; unsupported desktop capabilities are explicit;
    desktop target observation is distinct from shared frame acquisition;
    no input or trading side effect is possible through this port.
"""
