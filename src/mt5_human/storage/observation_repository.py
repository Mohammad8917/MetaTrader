"""Persistence boundary for structured observation records.

Single responsibility:
    Persist and retrieve accepted or explicitly rejected observation envelopes
    together with their provenance and references to frame artifacts.

Owns:
    - Observation identity, timestamps, chart/session association and status.
    - Structured detector-result references and validation/acceptance metadata.
    - Links to screenshot/frame artifacts stored by screenshot_repository.py.

Does not own:
    - Raw screenshot/image byte storage or image encoding.
    - Screen capture, Vision extraction, observation acceptance or readiness.
    - Analysis, drawing verification, or workflow orchestration.

Acceptance criteria:
    Observation records preserve frame identity and provenance; artifact links
    are explicit; partial/rejected states remain visible; image payloads are
    stored only through the dedicated screenshot artifact repository.
"""
