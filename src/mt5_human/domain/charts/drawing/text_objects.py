"""Text-box and callout object geometry for chart annotations.

Single responsibility:
    Define anchored text-box/callout structures, their attachment point,
    optional leader geometry, and layout-independent bounds semantics.

Owns:
    - Text-box anchor role and optional second anchor for leader/callout tail.
    - Relationship between annotation text and the referenced chart location.
    - Explicit box/leader geometry constraints and text-content reference.
    - Distinction between point labels and bounded text-box annotations.

Does not own:
    - Text content validation and label semantics (labels.py owns those).
    - Font metrics, wrapping, pixel sizing, rendering, or platform typography.
    - OCR, market commentary generation, auto-analysis, or trade instructions.
    - UI creation, mouse/keyboard interaction, screenshot verification,
      terminal APIs, or persistence.

Inputs/outputs:
    Validated text reference, typed anchor(s), and optional layout-independent
    box/leader parameters in; immutable text-object specification or typed
    validation failure out.

Dependencies:
    Labels, drawing specifications, coordinate values, and shared constraints.

Acceptance criteria:
    Text content and geometric anchoring remain separate; callout leader
    semantics are explicit; pixel layout is delegated to the presentation
    adapter and no market meaning is generated.
"""