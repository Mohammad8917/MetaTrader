"""Validates interaction-dispatch receipts, not chart outcomes.

Sole responsibility:
    Check consistency between an interaction sequence and its returned
    adapter receipts: correlation IDs, command ordering, terminal statuses,
    partial execution and held-input release state.

Does not own:
    Screenshot analysis, chart-object detection, geometry comparison,
    intended-versus-observed matching, semantic drawing verification,
    application recovery decisions, or input dispatch.

Boundary:
    visual_controller invokes this validator after dispatch. The
    drawing_workflow and Domain lifecycle verification own whether the
    intended chart object actually appeared with correct semantics.
    A valid dispatch receipt is never proof of a successful drawing.
"""