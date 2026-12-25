"""Semantic text-label content and anchoring rules for chart annotations.

Single responsibility:
    Define text annotation content, anchor association, and text-related
    domain constraints without controlling visual rendering.

Owns:
    - Label text value, bounded length, encoding validity, and optional
      semantic category supplied by the caller.
    - Anchor association and placement intent in chart-coordinate space.
    - Optional links to a referenced drawing/object identity.
    - Validation that labels cannot contain executable markup or commands.

Does not own:
    - Font rendering, glyph measurement, pixel offsets, color/theme selection,
      or platform font fallback.
    - OCR or reading existing chart labels from screenshots.
    - Generating analysis conclusions, trade instructions, or auto-labeling
      market structures.
    - Mouse/keyboard input, persistence, or terminal APIs.

Inputs/outputs:
    Explicit text, anchor, and optional object reference in; immutable label
    specification or typed content/anchor validation failure out.

Dependencies:
    Drawing specifications, chart coordinates, and neutral object identity.

Security:
    Treat label text as untrusted display data; bound its size and reject
    control characters or executable content according to canonical policy.

Acceptance criteria:
    Text and anchor are preserved exactly after validation; no execution,
    OCR, rendering, or market interpretation occurs.
"""