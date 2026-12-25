"""Pure duplicate grouping for normalized observed chart-object candidates.

Single responsibility:
    Identify duplicate or near-duplicate groups within an already-normalized
    set of observed chart-object descriptions, using explicit identity and
    geometry criteria.

Owns:
    - Comparing stable object identity where available.
    - Grouping candidates that satisfy declared semantic and geometric
      duplicate criteria.
    - Returning ambiguity and confidence information without choosing a
      destructive winner.

Does not own:
    - Matching intended drawings to observed objects; that belongs to
      matching.py.
    - Pixel-level object detection, screenshot capture, or OCR.
    - Ownership decisions, deletion, reconciliation, or persistence.
    - Silently collapsing candidates or selecting one as authoritative.

Boundary:
    This module is a narrowly-scoped pure helper for matching only when
    duplicate grouping is independently needed. It must not grow a second
    general matching engine. If no distinct algorithm or consumer is
    demonstrated, its logic belongs inside matching.py and this file should
    be reconsidered during the final inventory review.

Inputs/outputs:
    Normalized object candidates and explicit duplicate tolerances in;
    deterministic duplicate groups and ambiguity reasons out.

Dependencies:
    Chart-object models and geometry value objects only.

Acceptance criteria:
    Similarity never proves ownership; uncertain groups remain ambiguous;
    output is deterministic; no mutation or I/O occurs.
"""
