"""Persistence contract boundary for application-owned records.

Single responsibility:
    Define source-neutral persistence contracts for the distinct records
    the application must store and retrieve, while leaving storage technology
    and transaction mechanics to infrastructure adapters.

Owns:
    - Narrow repository contracts for explicitly identified aggregates such
      as observations, analyses, drawing-operation records, sessions, and
      evidence references.
    - Typed save/load/query outcomes, stable identifiers, and version or
      concurrency metadata where required.
    - Explicit not-found, conflict, unavailable, and persistence-failure
      outcomes.

Does not own:
    - Database schemas, SQL, ORM models, filesystem paths, serialization
      formats, connection pools, or migrations.
    - Business rules, analysis, drawing ownership, workflow orchestration,
      or evidence acceptance decisions.
    - A universal generic CRUD abstraction that erases aggregate-specific
      invariants.
    - Logging, metrics, or audit policy merely because they are persisted.

Boundary design:
    Each repository contract must have one clear aggregate/data owner and
    the smallest operations required by its use cases. Do not create a
    separate repository solely to mirror a filename or table. Do not combine
    records with different lifecycle, access, retention, or consistency
    requirements into an undifferentiated repository.

Dependencies:
    Contracts may use domain/application data models and neutral identifiers.
    They must not import concrete storage or infrastructure packages.

Reliability and security:
    Persistence outcomes must be explicit; callers must not assume a write
    succeeded before confirmation. Sensitive evidence and metadata follow
    canonical access, redaction, and retention policies.

Acceptance criteria:
    Application code depends on narrow storage abstractions; storage
    technology is replaceable; aggregate invariants remain explicit; no
    business logic or platform I/O is implemented in this module.
"""
