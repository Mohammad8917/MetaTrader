"""Locates visible toolbar controls and reports visual control candidates.

Sole responsibility:
    Detect candidate toolbar regions/icons and their pixel bounds,
    confidence and source-frame provenance.

Does not own:
    Choosing a drawing tool, deciding whether a tool is supported,
    activating controls, clicking, or interpreting drawing intent.

Boundary:
    tool_selector maps a domain tool specification to a verified runtime
    capability. toolbar_navigation uses these visual candidates to build
    an interaction request; visual_controller owns dispatch.
"""