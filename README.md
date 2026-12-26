# MetaTrader

> **Repository identity:** This repository is `Mohammad8917/MetaTrader`. It is an independent visual-only MetaTrader chart-understanding and drawing project. It is not `MT5-HUMAN-FOUNDATION`. Imported Foundation documents are preserved for reference, not silently treated as MetaTrader policy.

## Start here

- [Project Documentation Governance](docs/PROJECT_DOCUMENTATION_GOVERNANCE.md) — authoritative document map, policy adoption status, evidence rules and Python compatibility target.
- [Chart Architecture](docs/charts/ARCHITECTURE.md) — product objective, layers, dependency direction, visual-only boundaries and supported platform intent.
- [Chart File Responsibility Register](docs/charts/FILE_RESPONSIBILITIES.md) — file ownership, non-responsibilities, layer placement and implementation gates.

## Project-specific architecture

The project-specific architecture documents and ADRs below define MetaTrader product boundaries and decisions. Their statements describe intended architecture; they do not prove implementation or platform support.

## Inherited engineering references — not yet adopted

The following documents are retained because they contain useful engineering material. They originated in another repository and are **reference material only** until independently adapted, mapped to MetaTrader requirements, reviewed for relevance and approved:

- [Python Coding Standard — inherited master reference](docs/standards/PYTHON_CODING_STANDARD_MASTER.md)
- [Architecture and Boundaries — inherited reference](docs/standards/ARCHITECTURE_AND_BOUNDARIES.md)
- [Quality and Typing — inherited reference](docs/standards/QUALITY_AND_TYPING.md)
- [Testing and Verification — inherited reference](docs/standards/TESTING_AND_VERIFICATION.md)
- [Security and Supply Chain — inherited reference](docs/standards/SECURITY_AND_SUPPLY_CHAIN.md)
- [Reliability, Concurrency and Observability — inherited reference](docs/standards/RELIABILITY_CONCURRENCY_OBSERVABILITY.md)
- [Performance and Numerical Correctness — inherited reference](docs/standards/PERFORMANCE_AND_NUMERICAL_CORRECTNESS.md)
- [Dependency, Build, Release and CI — inherited reference](docs/standards/DEPENDENCY_BUILD_RELEASE_CI.md)
- [Governance and Compliance Evidence — inherited reference](docs/standards/ENGINEERING_GOVERNANCE_AND_EVIDENCE.md)
- [Requirements Traceability Matrix — imported historical register](docs/standards/REQUIREMENTS_TRACEABILITY.md)

## Historical imported work records — not active

- [Imported execution backlog](docs/EXECUTION_BACKLOG.md)
- [Imported WB-001 semantic-overlap report](docs/audits/WB-001_SEMANTIC_OVERLAP_CANDIDATE_REVIEW.md)

These records are preserved for provenance. Their WB-001/WB-002/WB-003 work items, old repository approvals, branch instructions and historical counts do not authorize or schedule work in this repository.

## Architecture decisions

- [ADR-0001 — Terminal process-launch boundary](docs/adr/ADR-0001-terminal-process-launch-boundary.md)
- [ADR-0002 — Remove unconsumed duplicate placeholders](docs/adr/ADR-0002-remove-unconsumed-duplicate-placeholders.md)
- [ADR-0003 — Resolve broker and observation responsibilities](docs/adr/ADR-0003-resolve-broker-and-observation-responsibilities.md)

## Evidence rule

A documented responsibility or intended design is not implementation proof. A capability is considered implemented or supported only after source inspection, executable tests, applicable platform verification, CI evidence and independent review. Empty configuration, package metadata or workflow files do not enforce a standard.
