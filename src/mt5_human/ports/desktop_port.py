"""Application-facing operations for visual desktop observation.

Single responsibility:
    Declare callable capabilities for discovering/identifying a desktop
    target, observing focus/geometry, and requesting a visual frame through the shared visual-observation port. Platform
    mechanics belong to desktop adapters.

Owns:
    - Port Protocols and operation request/result boundaries for desktop target
      discovery and focus/geometry observation.
    - Capability availability and explicit unsupported/not-found/
      inaccessible/partial/failed outcomes.
    - Deadline and cancellation requirements for each requested operation.

Does not own:
    - Shared frame acquisition requests/results; those belong to
      ports/visual_observation_port.py. Shared frame identity, dimensions,
      pixel format, color space, capture timestamps, crop/orientation and
      coordinate-frame schemas belong to contracts/visual_frame.py.
    - Windows/Linux/Android APIs, native handles, screenshot libraries,
      window enumeration implementations, or process launching.
    - Mouse/keyboard input dispatch; that belongs to input_port.py.
    - OCR, image interpretation, chart analysis, or coordinate semantics.
    - MetaTrader APIs, MQL5 bridges, broker connections, or trading actions.

Contract boundary:
    Requests identify the intended session/window and carry bounded
    deadlines and cancellation where applicable. Results reference the
    shared visual-frame contract and distinguish unsupported capability,
    not found, inaccessible, stale, partial and successful outcomes.
    Missing metadata or evidence must not be fabricated.

Dependencies:
    May depend on neutral desktop-target identifiers only; it must not own or
    depend on the shared visual-frame acquisition contract.
    Must not import concrete platform, GUI, Vision or MetaTrader packages.

Security and reliability:
    Expose least-privilege observation capabilities. Do not return or log
    credentials or unnecessary account-sensitive screen content. Capture
    operations must be bounded and cancellable.

Acceptance criteria:
    Application code can request observation without knowing the operating
    system; desktop target/focus/geometry operations are distinct from shared frame
    acquisition; unsupported desktop capabilities are explicit; no input or trading side effect
    is possible through this port.
"""
