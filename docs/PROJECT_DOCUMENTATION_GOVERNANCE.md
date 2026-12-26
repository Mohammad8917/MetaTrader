# Project Documentation Governance

- **Project:** MetaTrader
- **Repository:** [Mohammad8917/MetaTrader](https://github.com/Mohammad8917/MetaTrader)
- **Reviewed branch:** `feature/chart-architecture-foundation`
- **Baseline reviewed:** `c3aa7ed5c08dd999555b5f11a1642befe71ac91a`
- **Review date:** 2026-12-26
- **Status:** Project-specific documentation authority and adoption boundary

## 1. Purpose

This document establishes which documents govern the MetaTrader repository, how inherited material is retained, and what evidence is required before a requirement, implementation or platform capability can be called accepted.

The repository `Mohammad8917/MetaTrader` is an independent project. It MUST NOT be conflated with `Mohammad8917/MT5-HUMAN-FOUNDATION`. Similar package names, shared authorship, copied wording or historical work-item identifiers do not establish project identity, requirement applicability, approval or evidence transfer.

## 2. Document authority for this repository

Until project-specific engineering standards are independently adapted and accepted, use this hierarchy:

1. **Project identity, product scope and non-negotiable capability boundaries:** this document and `docs/charts/ARCHITECTURE.md`.
2. **Per-file ownership, explicit non-responsibilities, layer placement and implementation gates:** `docs/charts/FILE_RESPONSIBILITIES.md`.
3. **Accepted architecture decisions:** the three ADRs in `docs/adr/`, each only within its stated scope and evidence limitations.
4. **Inherited standards, matrix, backlog and WB-001 report:** reference/history only. They are not normative for MetaTrader until independently adapted and accepted.

A document may be authoritative only for the subject it owns. The file-responsibility register does not override product safety boundaries; an ADR does not prove implementation; a coding standard does not prove CI enforcement.

## 3. Preservation and adaptation policy

The imported files are intentionally retained. No historical content, requirement, ID, audit finding or decision is deleted merely because it originated in another repository.

- `MT5HF-*` identifiers remain source-project identifiers. They MUST NOT be cited as MetaTrader requirement IDs.
- Links to `MT5-HUMAN-FOUNDATION` remain provenance links, not MetaTrader sources of authority.
- Foundation work items `WB-001`, `WB-002` and `WB-003`, their statuses, approvals, delegated permissions, branch instructions and completion gates do not apply to MetaTrader.
- The imported Requirements Traceability Matrix is not the MetaTrader requirements register. Its row counts and statuses MUST NOT be reported as MetaTrader compliance or backlog metrics.
- The imported Execution Backlog is not the active MetaTrader execution queue. Its permission statements MUST NOT authorize changes to `main` or any other branch.
- The imported WB-001 report is historical audit material for the Foundation repository. It MUST NOT be used as evidence that MetaTrader has passed an audit.
- Technical clauses that appear useful may be candidates for adoption. Before adoption, each must be checked for product applicability, source provenance, conflicts with the visual-only scope, exact owner, testable acceptance criteria and non-duplication. Preserve original wording in the source file; record MetaTrader-specific changes in a separately reviewed project document.

Do not globally rename IDs or mechanically replace repository names inside historical records. Such transformations would destroy provenance and could create false claims that an external audit or approval occurred.

## 4. Product and safety scope

The product-specific target is a visual-only MetaTrader chart understanding and drawing subsystem.

- It may observe chart/UI state and perform explicitly authorized, policy-checked visual chart operations.
- It MUST NOT submit, modify or close trading orders.
- It MUST NOT obtain hidden market/terminal state through undocumented APIs, MQL5 bridges, terminal memory, IPC or unapproved channels.
- Visual evidence, semantic interpretation, interaction dispatch and post-action verification are separate responsibilities.
- Unknown or uncertain outcomes MUST remain explicit; they must not be silently converted into success.
- Windows Desktop and Android are distinct platform targets. No platform capability is supported merely because a directory or placeholder exists.

These are product boundaries, not claims that executable safety enforcement already exists.

## 5. Python runtime target

### 5.1 Required compatibility range

The MetaTrader project target is CPython:

| Series | Policy |
|---|---|
| Python 3.12 and earlier | Unsupported; below the minimum |
| Python 3.13 | Required minimum and supported target |
| Python 3.14 | Supported target |
| Python 3.15 | Supported target and current latest stable feature series |
| Future stable series | Must be evaluated and adopted after full compatibility verification |

The supported range MUST include each successive stable CPython minor series from 3.13 while that series remains within upstream security support. The project MUST NOT claim compatibility with a series based only on syntax inspection or a successful run on another series.

### 5.2 Latest release at this review

As of 2026-12-26, the latest stable CPython feature series is 3.15, and the latest stable maintenance release is **Python 3.15.3**, released 2026-12-08. Python 3.14 and 3.13 remain active upstream series. The release facts are based on the official [Python 3.15.3 release page](https://www.python.org/downloads/release/python-3153/) and [Python downloads / active release table](https://www.python.org/downloads/).

Use the latest available maintenance release for each supported series when validating. Patch adoption must include dependency, tooling and regression checks.

### 5.3 Future-version adoption gate

Each newly published stable CPython minor series triggers a tracked compatibility review. The review must cover language and runtime behavior; standard-library changes; dependencies, wheels and build backends; type checker, linter, formatter and test-runner compatibility; packaging metadata and lockfile resolution; supported operating systems and actual platform adapters; performance, numerical/time behavior and regression risk.

A new series becomes supported only after all required gates pass on that series and every still-supported intermediate series. Pre-releases are for early compatibility testing; they do not count as stable support.

### 5.4 Enforcement status

At baseline c3aa7ed5c08dd999555b5f11a1642befe71ac91a, .python-version pins CPython 3.15.3 and .github/workflows/ci.yml runs compile checks plus six static AST architecture guards across CPython 3.13, 3.14 and 3.15. Exact-commit GitHub Actions run 51994299698 passed all three matrix jobs. This establishes only that the limited static-check pipeline executes on those interpreter series. pyproject.toml and uv.lock remain zero-byte files; there is no package metadata, build/install verification or reproducible dependency lock. Because the product source tree remains entirely empty or Docstring-only, the repository MUST NOT claim product runtime compatibility or platform support from this CI result.

## 6. Modern engineering standard — adoption gate

The inherited Python Master Policy contains modern engineering topics and useful controls, including strict typing, static analysis, reproducible dependency management, security, reliability, concurrency, numerical correctness, test strategy, CI and evidence-based governance. Its presence does not make those controls MetaTrader policy, and its Foundation-specific IDs and links are not portable requirement identities.

For MetaTrader, the engineering standard should be adopted in coherent, testable domains rather than copied wholesale. At minimum, the project-specific standard must address:

1. supported CPython matrix and packaging metadata;
2. dependency pinning, lockfile integrity and supply-chain review;
3. Ruff lint/format and strict static typing with a clearly bounded exception process;
4. architecture dependency rules and automated boundary tests;
5. public API typing, explicit error contracts and resource lifetime;
6. deterministic unit, contract, integration, security and platform tests;
7. coverage measured against executable code, without treating 100% as proof of correctness;
8. security boundaries, secret handling, file/process/input safety and fail-closed behavior;
9. cancellation, deadlines, monotonic time, concurrency ownership and recovery;
10. observability, evidence provenance, privacy and retention;
11. numerical correctness, units, timestamps and market/chart coordinate semantics;
12. CI across every supported Python series and actual supported platform capability;
13. reproducible builds, dependency provenance and release verification.

No tool version or coverage threshold is silently inherited from the Foundation documents. Select and pin tools only after checking compatibility with Python 3.13–3.15 and the project's real architecture. Prefer current stable tool releases at the time of adoption, with a recorded verification date.

## 7. Implementation and evidence claims

The following distinctions are mandatory:

- **Documented:** a design, responsibility or rule exists in a document.
- **Specified:** the relevant inputs, outputs, errors, invariants and acceptance criteria are precise.
- **Implemented:** executable code exists and owns the specified behavior.
- **Tested:** executable tests exercise the relevant behavior and failure modes.
- **Verified:** reproducible evidence exists for the exact commit, supported interpreter and relevant platform.
- **Accepted:** the designated project owner has reviewed and accepted the evidence.

These states MUST NOT be collapsed. A file name, Docstring, empty test file, architecture diagram, CI configuration or green result on one Python version does not prove the full capability.

## 8. Change control

Before a project-specific standard is adopted: identify its original source and preserve provenance; define MetaTrader applicability and exclusions; compare it with product architecture and safety boundaries; assign one canonical owner per requirement and responsibility; remove semantic duplication without weakening distinct controls; define measurable acceptance criteria and reproducible evidence; record exact source revision and approval; verify links, references and repository settings after change.

Changes to project-specific architecture or standards MUST be reviewed against the current branch HEAD. If the branch HEAD changes during a controlled edit, stop and re-evaluate the diff before proceeding.

## 9. Current conclusion

The project-specific chart architecture and file-responsibility register provide a useful design foundation. The imported standards contain substantial modern engineering material, but they are not yet a coherent, MetaTrader-specific and enforceable policy set. The Python target is explicitly 3.13–3.15 with rolling adoption of future stable series; as of this review, Python 3.15.3 is the latest stable release. The interpreter pin and a limited three-version static-check workflow now exist and have passed on exact commit c3aa7ed5c08dd999555b5f11a1642befe71ac91a. Product runtime support remains unproven because there is no executable product source, package metadata/build configuration or dependency lock; the current CI proves only syntax compilation and static architecture guards.

The next documentation work is to adapt the useful engineering controls to this product, reconcile each with the visual-only constraints and establish one MetaTrader-specific traceability source. Do not delete the inherited documents; preserve them as provenance and reference material.
