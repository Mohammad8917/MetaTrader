"""Stable domain identity and instrument context for one chart instance.

Single responsibility:
    Represent the logical identity of a chart independently of its current
    screen position, native window handle, or visual appearance.

Owns:
    - Stable chart/session-scoped identity.
    - Associated symbol/instrument and timeframe identity.
    - Equality, hashing, and validation rules for logical chart identity.

Does not own:
    - OS window/process identity or screenshot/frame identity.
    - Discovering charts, reading MT5, clicking, or persisting identity.
    - Market signals, drawing state, or order execution.

Inputs/outputs:
    Explicit validated chart/session identifiers, symbol identity, and
    timeframe in; immutable chart identity value object out.

Dependencies:
    Neutral instrument and timeframe value objects only.

Acceptance criteria:
    Identity is deterministic and independent of window coordinates;
    invalid or incomplete identifiers are rejected; no external lookup occurs.
"""
