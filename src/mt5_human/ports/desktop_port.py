"""Platform-neutral contract boundary for visual desktop observation.

Single responsibility:
    Define the application-facing capability boundary for observing a
    desktop session, its target window, and visual frames. Platform-specific
    window and capture mechanics belong to desktop adapters.

Owns:
    - The abstract outcomes and data contracts needed to identify a target
      window/session and request a visual frame.
    - Explicit capability reporting for discovery, focus state, geometry,
      and capture where supported.
    - Freshness, frame identity, dimensions, and capture-status metadata
      required by callers to validate an observation.

Does not own:
    - Windows/Linux/Android APIs, native handles, screenshot libraries,
      window enumeration implementations, or process launching.
    - Mouse/keyboard input dispatch; that belongs to input_port.py.
    - OCR, image interpretation, chart analysis, or coordinate semantics.
    - MetaTrader APIs, MQL5 bridges, broker connections, or trading actions.

Contract boundary:
    Inputs must identify the intended session/window and carry bounded
    deadlines and cancellation where applicable. Outputs must distinguish
    unsupported capability, not found, inaccessible, stale, partial, and
    successful capture states; missing data must not be fabricated.

Dependencies:
    This module defines inward-facing abstractions and may depend only on
    shared contracts and domain-neutral value types. It must not import
    concrete platform or GUI packages.

Security and reliability:
    Expose least-privilege observation capabilities. Do not return or log
    credentials or unnecessary account-sensitive screen content. Capture
    operations must be bounded and cancellable.

Acceptance criteria:
    Application code can request and validate visual observation without
    knowing the operating system; unsupported capabilities are explicit;
    no input or trading side effect is possible through this port.
"""
