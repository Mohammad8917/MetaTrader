"""Application-facing Port for narrow aggregate-specific persistence operations.

Sole responsibility:
    Declare callable repository Protocols for the records required by
    identified Application use cases.

Owns:
    - Narrow callable operation surfaces and adapter conformance obligations.
    - The aggregate-specific persistence capabilities required by consumers.

Does not own:
    - Request/result/status/error data schemas or typed persistence outcomes;
      Protocol signatures use already approved Contract/Domain types.
    - Database schemas, SQL, ORM models, filesystem paths, serialization,
      connection pools, migrations or transaction implementation.
    - Business rules, analysis, drawing ownership or workflow orchestration.
    - A universal generic CRUD abstraction or a Contract invented solely
      to mirror a repository filename.

Boundary:
    Each Protocol must trace to a concrete Application consumer and use
    canonical aggregate/data owners. Add a shared outcome Contract only
    when a real cross-layer schema and independent consumer are demonstrated.

Dependencies:
    Existing Domain/Contract values and neutral identifiers only; no concrete
    storage or infrastructure package.

Acceptance criteria:
    Application depends on narrow callable abstractions; storage technology
    remains replaceable; no business logic or platform I/O is implemented here.
"""