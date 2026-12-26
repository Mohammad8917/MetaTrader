"""Resolve a Domain-selected canonical tool against verified runtime capability.

Sole responsibility:
    Match the canonical drawing-tool ID already chosen by Domain planning
    to the current platform/build/profile capability descriptor for the
    requested operation, and fail closed unless that operation is SUPPORTED.

Does not own:
    - Market/regime/finding interpretation or semantic tool selection.
    - Toolbar pixel detection, activation, UI sequencing or input dispatch.
    - Drawing geometry, object identity, lifecycle permission or verification.
    - Inferring support from catalog membership or another operation's status.

Boundary:
    planning.py chooses the canonical tool; the MetaTrader adapter supplies
    evidence-backed per-operation descriptors; this selector resolves them;
    toolbar_navigation.py builds visible UI steps only after resolution.

Status:
    This file currently contains documentation only. No runtime capability
    is implemented or verified by this module.
"""
