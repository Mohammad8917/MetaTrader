"""Domain specifications for analytical drawing constructions.

Single responsibility:
    Define the semantic parameters and geometric construction families of
    chart tools that combine multiple primitives into an analytical overlay.

Owns:
    - Neutral definitions for supported analytical constructions and their
      required anchors, component geometry, and parameters.
    - Relationships between a construction and its constituent drawing
      primitives.
    - Validation that a construction is geometrically well-defined.

Does not own:
    - Market interpretation, trend/entry/exit recommendations, signal
      generation, or claims that a construction predicts price.
    - The detailed algorithms owned by fibonacci.py, gann.py, pitchforks.py,
      channels.py, or elliott.py.
    - Toolbar discovery, tool selection, mouse/keyboard actions, or UI checks.
    - MT5 API enums, terminal object IDs, broker data, or persistence.

Boundary:
    This module defines the shared analytical-tool taxonomy and composition
    contract only. Each family-specific module remains authoritative for its
    own parameters and geometry; no duplicate implementation is allowed.

Acceptance criteria:
    Every construction has explicit anchors and component semantics;
    unsupported constructions are rejected; output is deterministic and
    contains no market opinion or platform side effect.
"""