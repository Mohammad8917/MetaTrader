"""Maps canonical drawing tool identifiers to verified MT5 UI capabilities.

Sole responsibility:
    Translate a Domain drawing-tool identifier and required interaction
    semantics into the MetaTrader UI control/capability descriptor verified
    for the active terminal build and platform.

Owns:
    - Explicit mapping metadata between canonical tool IDs and visible
      terminal controls.
    - Capability availability and known limitations for verified builds.
    - Unsupported/unverified outcomes when mapping evidence is absent.

Does not own:
    - Defining tool geometry or changing Domain drawing specifications.
    - Claiming runtime support from a static catalog entry alone.
    - Detecting toolbar pixels, navigating/selecting controls, clicking,
      executing gestures, or verifying created chart objects.
    - Direct MT5 object APIs, MQL5 bridge control, or trading operations.

Boundary:
    Domain specifications define tool meaning; this adapter reports
    platform-specific visual capability metadata; tool_selector resolves
    the capability; toolbar_navigation builds UI steps; visual_controller
    dispatches them. No layer may skip this verified capability check.
"""