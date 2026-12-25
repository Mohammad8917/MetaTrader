"""Pure identity and metadata index for chart objects managed by the application.

Single responsibility:
    Define lookup/indexing semantics for stable chart-object identities and
    their non-sensitive domain metadata; it is not the persistence store.

Owns:
    - Mapping stable object identifiers to validated object metadata.
    - Detecting duplicate identity registration and conflicting metadata.
    - Producing immutable lookup results and registry consistency findings.

Does not own:
    - Discovering objects on screen, assigning ownership from appearance,
      matching intended drawings, or authorizing mutation.
    - Durable persistence, database transactions, or storage lifecycle.
    - Creating/editing/deleting terminal objects or coordinating workflows.

Boundary:
    The registry must not become a second source of truth alongside
    repositories. If durable state is required, the storage repository owns
    it and this module only defines domain identity/index rules.

Dependencies:
    Chart-object identity, ownership classification, and metadata value
    objects only. No Application, Vision, GUI, storage, or MT5 imports.

Acceptance criteria:
    Identity conflicts are explicit; lookup is deterministic; no I/O or
    mutable global state is introduced; unknown ownership remains protected.
"""
