"""Application-layer package boundary.

Responsibility:
    Group application use cases and workflow coordinators. This package is
    the boundary where user intent is translated into ordered calls to
    domain policies and explicitly declared ports.

Allowed:
    - Expose stable application-level entry points only when a concrete
      public API is required.
    - Document package-level architectural constraints.

Forbidden:
    - Importing platform, GUI, database, broker, or MetaTrader SDKs.
    - Performing I/O, starting processes, capturing screens, or sending
      mouse/keyboard input during package import.
    - Re-exporting implementation details merely for convenience.
    - Owning domain rules, image interpretation, persistence mechanics,
      or trading/order execution.

Dependencies:
    Application modules may depend inward on domain models and policies,
    application contracts, and declared ports. Concrete adapters are
    supplied from the composition boundary and must not be imported here.

Side effects and errors:
    Importing this package must be side-effect free. Runtime failures belong
    to the use case that invokes the relevant port and must remain explicit.

Acceptance boundary:
    Importing the package performs no external operation; dependency checks
    show no inward-to-outward layer violation; public exports, if any, are
    deliberate and covered by API tests.
"""
