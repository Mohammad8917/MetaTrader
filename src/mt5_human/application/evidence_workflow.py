"""Coordinates capture and association of evidence for application operations.

Single responsibility:
    Ensure that evidence required by a workflow is requested, correlated,
    validated for completeness, and handed to the evidence persistence
    boundary without owning storage mechanics.

Owns:
    - Defining which workflow stages require pre-action, post-action, or
      failure evidence by reference to canonical policy.
    - Correlating evidence with operation, chart/session, frame, and
      observation identifiers.
    - Checking evidence presence, ordering, and metadata completeness.
    - Coordinating redaction requirements before evidence leaves the
      application boundary.
    - Reporting missing or incomplete evidence as an explicit workflow
      condition.

Does not own:
    - Screenshot capture, image encoding, filesystem/database access, or
      retention/deletion implementation.
    - Audit policy definitions, logging transports, metrics, or event
      serialization.
    - Reinterpreting observations or deciding whether an action succeeded.
    - Capturing more sensitive screen content than the approved evidence
      policy requires.

Inputs:
    Operation context, evidence requirements, references to observations
    and action outcomes, and an evidence-port interface.

Outputs:
    A correlated evidence manifest/reference set with completeness and
    redaction status. This workflow does not claim that evidence is durable
    until the persistence boundary confirms it.

Dependencies:
    May depend on application contracts, evidence metadata value objects,
    security policy interfaces, and declared evidence ports. Must not import
    concrete storage, filesystem, desktop, or image libraries.

Security and reliability:
    Minimize sensitive data, apply bounded evidence operations, preserve
    failures, and propagate cancellation. Never place credentials, account
    identifiers, or unredacted sensitive screen data in ordinary logs.

Acceptance criteria:
    Evidence is linked to the exact operation and observation; missing
    evidence is visible; redaction is enforced before persistence; storage
    implementation remains outside this module.
"""
