# Chart Architecture

- Project: MetaTrader
- Document version: 0.3.5
- Python target: CPython 3.13, 3.14 and 3.15; latest stable maintenance release of each supported series preferred. Latest stable CPython at this review: 3.15.3 (2026-12-26). Later stable feature series only after compatibility verification.
- Author: mohamad hasanzadeh
- Repository: https://github.com/Mohammad8917/MetaTrader

**Status note:** This document defines target architectural ownership and approved future boundaries. It is not evidence that a module is implemented, a capability is available, or a platform is supported. Current implementation status is recorded separately in the responsibility register and execution backlog.

## Objective

Build a visual-only, verifiable MT5 chart understanding and drawing subsystem. It may observe charts and operate drawing tools through approved visual interaction. It must never submit, modify or close trading orders.

## Normative chart, drawing and analysis specification

[CHART_DRAWING_ANALYSIS_SPECIFICATION.md](CHART_DRAWING_ANALYSIS_SPECIFICATION.md) is the single register for unresolved capability-level specification gaps in chart perception, geometry, drawing tools and market analysis. It supplements, but does not duplicate, the architecture and ownership decisions. This document defines layer/platform boundaries; the [File Responsibility Register](FILE_RESPONSIBILITIES.md) remains the exclusive authority for file/test ownership and responsibility boundaries; the gap register records only unresolved method-, geometry-, capability- and evidence-level details.

Do not restate ownership or architectural rules in the gap register. A capability is not fully specified or accepted merely because its owner is assigned or a gap is marked specified. Implementation, tests and platform support require independent, reproducible evidence.

## Ownership

- Domain: chart identity/state, geometry semantics, drawing specifications/constraints, lifecycle policy and canonical analytical finding value semantics. `domain/analysis/finding.py` owns the shared internal finding/provenance model; `domain/market_state/market_regime.py` owns final regime classification from validated specialist findings; specialists own their source measures/findings, and `market_snapshot.py` only assembles the point-in-time snapshot.
- Domain drawing planning owns the semantic mapping from an accepted finding/intent and validated market context to a canonical drawing-tool ID and side-effect-free plan. Interaction `tool_selector.py` performs only the later runtime match against verified per-build capability data; it does not decide analytical or market suitability.
- Application: workflow orchestration, deadlines, cancellation, readiness and recovery decisions. At the analysis boundary, `application/analysis_workflow.py` alone translates neutral finding DTOs from Contracts into canonical Domain finding values before Domain policy is invoked; Domain never imports Contracts, and Intelligence does not create a competing mapper. `analysis_engine.py` coordinates analysis execution but does not classify regimes or own specialist formulas.
- Contracts: platform-neutral data schemas only (requests, results, statuses, errors and evidence metadata); they contain no callable Protocols or I/O.
- Ports: callable Protocols only; each Protocol consumes/returns canonical Contract types and must not redeclare their data schemas. The shared visual-frame acquisition Port is an approved future boundary and is not yet materialized.
- Vision: screenshot quality assessment and visual observations with explicit confidence, uncertainty, provenance and freshness.
- Desktop adapters: OS-specific window discovery, focus, capture and low-level input behind shared capability Ports.
- Android adapters: future Android-specific implementations only for capabilities verified on real target devices; no Android capability is currently implemented or claimed.
- MetaTrader adapters: terminal-specific configuration, session observations and supported chart UI semantics; no trading/order API.
- Interaction: policy-checked visual action sequencing and dispatch through injected ports.
- Storage: evidence and state persistence; it does not decide what to draw or whether an observation is semantically correct.

## Platform architecture

Domain, Application and platform-neutral contracts are shared. Platform-specific capabilities are implemented by separate adapters.

- Windows Desktop capabilities may include process launch, window discovery/focus, screen capture, mouse and keyboard input. Each capability still requires implementation-specific verification and explicit authorization.
- Process launch has an approved four-file boundary, all still future and not materialized: `contracts/process.py` owns request/result/status/error data; `ports/process_port.py` owns the callable Protocol only; `adapters/desktop/process_controller.py` implements that Protocol for Windows Desktop; and `contracts/terminal.py` owns terminal identity/session/readiness/capability data. The MetaTrader launcher supplies only validated terminal-specific configuration and delegates process creation through the Port. Neither Application nor the terminal-session Port may call OS process APIs directly.
- The process-start data contract MUST accept only an explicitly approved executable identity/path and a structured argument vector; arbitrary shell strings, scripts, generic commands, inherited ambient secrets, and arbitrary environment mutation are prohibited. The callable Port MUST expose only this bounded operation using the canonical Contract types. Requests and results are bounded, cancellable, and explicit about unsupported, denied, failed, started, and uncertain outcomes.
- Android is a separate target with different operating-system permissions, lifecycle, screen geometry and input semantics. Desktop capabilities must not be assumed to exist on Android.
- `ports/visual_observation_port.py` is the approved shared platform-neutral frame-acquisition boundary, but is not yet materialized. `ports/desktop_port.py` is limited to desktop window/target discovery, focus and geometry; it must not become the shared capture abstraction.
- Platform adapters implement the shared capture capability only where supported. Unsupported Android capture/input/target-selection capabilities remain explicit and must not be emulated with semantically different behavior.
- The inspected feature branch contains a desktop adapter directory but no Android adapter directory. This is a repository inventory finding; Android capability must remain unclaimed until an adapter, capability profile and real-device verification exist.
- Capability contracts express what a platform can do and the result/uncertainty states. They must not expose OS/vendor classes to Domain or Application.
- Unsupported operations fail explicitly. A platform adapter must not silently emulate a capability with unsafe or semantically different behavior.
- Input ownership is serialized: one interaction transaction at a time. Focus, target identity, coordinate frame and observation freshness are checked before dispatch.
- Held keys/buttons must be released on cancellation/failure where supported. If release cannot be confirmed, return an uncertain state and block further input until reconciliation.

## Terminal lifecycle

A process being alive, a terminal window being visible/focused, a terminal session being usable and a chart being ready are separate states.

- The MetaTrader launcher is designed to resolve validated terminal-specific launch configuration and request process launch through the approved future `ports/process_port.py`; neither that Port nor the platform process adapter is implemented yet. The launcher must not create processes itself.
- `contracts/process.py`, `ports/process_port.py`, `adapters/desktop/process_controller.py` and `contracts/terminal.py` are future files and none currently exists. The Contract files own data schemas; the Port owns only the callable Protocol; the adapter owns Windows process mechanics. Android remains explicitly unsupported for process launch until a separate Android implementation and real-device evidence establish a safe supported mechanism.
- Desktop adapters own OS process/window primitives and desktop focus/capture/input mechanics; Application requests capabilities through Ports. Process creation is isolated in the process-controller adapter, while window observation/focus remains in `window_observer.py` and `desktop_port.py`.
- The shared visual-observation Port does not expose platform-specific window handles or image-library objects.
- The terminal-session adapter is assigned to observe and normalize terminal-specific session state; its current module is docstring-only, so no runtime observation capability is claimed.
- Terminal status observations belong to `adapters/metatrader/terminal_session.py`; Application readiness/lifecycle coordination belongs to `application/terminal_lifecycle.py`. The redundant `adapters/metatrader/terminal_health.py` placeholder was removed; do not introduce a second session/readiness state machine without a separately approved signal and consumer.
- Application is assigned to orchestrate launch, bounded wait, readiness evaluation, loss detection, cancellation and recovery; the current lifecycle module is architectural documentation only, not an implemented workflow.
- Chart readiness is decided only from fresh, valid observations and the capabilities required by the requested workflow.

## Visual observation and market-data source authority

The MT5 observation pipeline is visual-only. It derives chart facts from an explicitly identified screen frame and typed Vision observations; it must not repair missing or uncertain visual facts through a hidden terminal API, broker feed, MQL5 bridge, terminal memory/IPC or undocumented channel.

The intended single-frame lifecycle is:

1. Application identifies the target terminal/chart and requests desktop target/focus/geometry observations through the desktop capability Port.
2. Application requests one frame through the shared `ports/visual_observation_port.py` boundary (approved, not yet materialized). The Port is specified to use `contracts/visual_frame.py`, now implemented on the feature branch as a platform-neutral immutable schema for frame metadata and one `bytes` pixel snapshot. The capture adapter must create the snapshot and transfer ownership at publication; the contract rejects borrowed mutable buffers, memoryviews, native handles and image-library objects. Its current schema validates the declared pixel layout, but profile-specific resource ceilings, capture cancellation and adapter conformance remain acceptance gates.
3. Vision evaluates image quality and emits typed, provenance-bearing candidate observations through `contracts/vision_observations.py`, now implemented on the feature branch. The Contract preserves frame/candidate identity, raw text, pixel-space geometry, detector score semantics and explicit uncertainty/status; it does not interpret market values or establish chart readiness.
4. `application/market_observation.py` validates target/frame identity, freshness, completeness, confidence and uncertainty, then returns one accepted or rejected observation envelope.
5. Application evidence coordination persists structured observation/evidence metadata through its repository boundary; raw frame bytes are persisted separately by the screenshot artifact repository.

These steps remain target architecture until `ports/visual_observation_port.py`, concrete capture/vision adapters and the end-to-end Application workflow are implemented and verified. The two visual Contracts now exist on the feature branch, but their existence alone does not prove acquisition, detector correctness or Application acceptance. The presence of `contracts/visual_frame.py` alone proves neither successful frame acquisition nor semantic chart observation. Desktop target observation is not frame capture. Frame capture is not semantic observation. A quality score is not chart readiness. An input/capture acknowledgement is not proof of correct chart state. Every boundary must preserve explicit unsupported, unavailable, partial, failed and uncertain outcomes.

`ports/market_data_port.py` is not part of this visual observation pipeline and must never fill unreadable or missing visual evidence. It remains unavailable unless a separate, independently approved read-only source is justified with explicit permissions, provenance, freshness, licensing and security review. It must not be implemented through a broker/MetaTrader API, MQL5 bridge, terminal memory/IPC, undocumented terminal protocol or account/trading capability. The presence of `contracts/market_data.py` defines only a neutral data-schema boundary; it does not authorize acquisition or a non-visual MT5 data path.

Frame payload contracts must explicitly define ownership, mutability, copying, lifetime/release semantics, maximum dimensions/bytes, color/pixel format, coordinate space and cancellation/partial-failure behavior. Do not expose platform-specific image objects or native handles to Domain/Application. Do not create a second capture Port or duplicate frame/detector schemas.

No Windows/Android parity is implied. Desktop capture requires validation on the actual supported Windows/MetaTrader setup. Android capture remains unsupported until a distinct adapter/capability profile and real-device evidence establish its semantics and safety.

## Drawing interaction lifecycle

1. Application receives a drawing intent and obtains a domain-validated, side-effect-free plan.
2. Application checks authorization, current chart identity, state version and calibration freshness.
3. Interaction selects a verified tool capability and represents the required ordered UI actions.
4. The platform adapter dispatches only authorized low-level input within deadlines and resource bounds.
5. Vision independently observes the resulting chart state.
6. Application reconciles expected and observed state and classifies accepted, failed or unknown.
7. Storage records the operation and linked evidence under privacy/retention policy.

An input API returning successfully is not proof that a drawing succeeded. Unknown outcomes block automatic retries. Reconciliation and fresh observation are mandatory before any recovery action.

## Non-negotiable boundaries

1. Domain imports no GUI, OS, MT5 or storage implementation.
2. Vision reports observations, never fabricated certainty.
3. Coordinate transforms become stale when source layout/scale changes.
4. Drawing plans are inspectable and side-effect-free before execution.
5. Unknown/user-owned objects are protected from destructive changes.
6. Every executed drawing operation requires independent post-action verification.
7. Uncertain state blocks unsafe interaction.
8. No chart module exposes order execution.
9. Application depends on ports/contracts, not concrete platform adapters.
10. Platform capability claims require evidence from the actual supported platform and target MetaTrader client.

## Reliability and security

- Deadlines and elapsed-time decisions use a monotonic clock. Wall-clock timestamps are retained only as provenance.
- Retries are bounded and limited to transient, demonstrably idempotent operations. Reconcile before retry; never blindly repeat a potentially partial mouse/keyboard action.
- Cancellation propagates through Application and adapters. Input adapters release held state where possible and report uncertainty when they cannot confirm release.
- Process launch uses a validated executable path and argument vector; arbitrary shell execution is prohibited.
- Image sizes, operation counts, queues and execution time are bounded.
- Screenshots and evidence are sensitive by default. Access, redaction, retention and deletion are explicit; credentials and account identifiers must not enter logs or published artifacts.
- Trading actions remain outside the system's capability surface. Only allowlisted non-trading chart operations are permitted.

## Quality

Complete typing, Mypy strict, Ruff, explicit errors, deterministic tests, finite numeric values, explicit units and timezone-aware timestamps are required. Unit tests must not require a live MT5 terminal or desktop session. Contract and integration tests must prove adapter behavior; mocks alone do not prove real platform integration.

## Python compatibility

The intended interpreter policy is **CPython 3.13 as the minimum**, with **3.13, 3.14 and 3.15 all supported** while each series remains within the upstream security-support lifecycle. Python 3.12 and earlier are outside the target.

- The project MUST test every supported minor series, not only the oldest and newest endpoints.
- The latest stable maintenance release in each supported minor series SHOULD be used for compatibility verification. At the 2026-12-26 review point, the latest stable CPython release is **3.15.3**, published on 2026-12-08. See [Python 3.15.3 release](https://www.python.org/downloads/release/python-3153/) and [Python active release status](https://www.python.org/downloads/).
- Every new stable CPython feature series MUST trigger a tracked compatibility review covering runtime behavior, standard library, dependencies/wheels, typing tools, build tooling, platform support, performance and regression risk. It becomes supported only after the full required quality/test matrix passes.
- Maintenance releases within a supported series SHOULD be adopted promptly after dependency and regression checks. A newer patch release does not change the declared minor-series support range.
- The canonical package metadata, developer tooling, lockfile and CI matrix MUST agree with this policy. A documentation statement alone is not proof of support.

**Latest verified evidence baseline (commit `9b72ef384616f906cfcdf82d8042002e9dd24b75`, tree `e8cae144f6f54705fb22f461f024b21b33bbea4f`):** `.python-version` contains `3.15.3`; `.github/workflows/ci.yml` tests CPython `3.13`, `3.14` and `3.15`. Workflow run [52008415294](https://github.com/Mohammad8917/MetaTrader/actions/runs/52008415294) succeeded for this exact baseline, with all three matrix jobs passing compilation, unit tests, contract tests and the six static architecture tests. The workflow does not build/install the package, resolve dependencies, run Ruff/Mypy/coverage/security suites, or exercise a real MetaTrader client. `pyproject.toml` and `uv.lock` remain zero-byte. Consequently, this workflow proves the tested source/test execution and encoded static guards for those interpreter versions; it does not prove package compatibility, full quality enforcement or product/platform support. The 3.13–3.15 range remains the declared target and must not be described as fully validated support until the complete quality, package and runtime test matrix passes. Re-read these values whenever the branch HEAD changes.
