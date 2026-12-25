# Chart File Responsibility Register

- Project: MetaTrader
- Document version: 0.2.0
- Python target: 3.13–3.15; later stable releases after verification
- Author: mohamad hasanzadeh
- Repository: https://github.com/Mohammad8917/MetaTrader

This register defines exclusive ownership for the chart foundation files introduced in this change. Existing chart files remain subject to a subsequent file-by-file audit before implementation.

| File | Exclusive responsibility | Must not own |
|---|---|---|
| domain/charts/model/chart_identity.py | Stable chart identity | Screen detection, terminal access |
| domain/charts/model/chart_state.py | Immutable observed-state model | Observation and persistence |
| domain/charts/model/chart_layout.py | Logical chart regions | Image recognition |
| domain/charts/model/subwindow.py | Subwindow domain model | Indicator calculations |
| domain/charts/geometry/scale.py | Scale semantics | OCR and pixel extraction |
| domain/charts/geometry/transform.py | Pure coordinate transforms | Calibration observation and clicking |
| domain/charts/geometry/calibration_quality.py | Calibration quality policy | Screenshot processing |
| domain/charts/drawing/specifications.py | Canonical tool specifications | Tool execution |
| domain/charts/drawing/constraints.py | Drawing-intent validation | Market decisions and UI actions |
| domain/charts/drawing/planning.py | Side-effect-free drawing plans | Mouse/keyboard execution |
| domain/charts/lifecycle/ownership.py | Object ownership policy | Object discovery or mutation |
| domain/charts/lifecycle/matching.py | Intended/observed object matching | UI and persistence |
| domain/charts/lifecycle/change_detection.py | State-difference classification | Polling and recalibration |
| contracts/chart_state.py | Chart-state boundary contract | Concrete adapters |
| contracts/drawing_plan.py | Drawing-plan boundary contract | Geometry implementation |
| adapters/vision/chart_layout_reader.py | Visual layout observations | Domain layout policy |
| adapters/vision/scale_observer.py | Visual scale observations | Scale mathematics |
| application/chart_state_workflow.py | Chart-state orchestration | Domain algorithms and adapter internals |

## Desktop, terminal and platform boundaries

These are architectural ownership decisions for existing paths, not claims that placeholder modules already implement the behaviors.

| File | Exclusive responsibility | Must not own |
|---|---|---|
| adapters/desktop/screen_capture.py | Acquire a bounded raw screen image and attach capture metadata (time, dimensions, pixel format and coordinate frame) | OCR, chart interpretation, calibration, persistent storage |
| adapters/desktop/window_observer.py | Discover desktop windows and observe window identity, focus state and geometry | MT5 chart semantics, terminal readiness policy, drawing decisions |
| adapters/desktop/mouse_controller.py | Execute authorized low-level mouse input and report execution/uncertainty | Coordinate meaning, drawing geometry, tool selection, ownership or verification |
| adapters/desktop/keyboard_controller.py | Execute allowlisted low-level key input with bounded duration and safe key release | Tool selection policy, trading commands, focus policy or market analysis |
| adapters/metatrader/terminal_launcher.py | Resolve terminal-specific launch configuration and request launch through a platform process capability | Direct OS process management in Application, arbitrary shell execution, order execution |
| adapters/metatrader/terminal_session.py | Observe and normalize MetaTrader-specific session state through ports | OS window focus, input execution, final workflow readiness decisions |
| adapters/metatrader/terminal_health.py | Collect terminal health signals and report evidence with freshness/provenance | Owning a second session state machine or deciding chart readiness |
| application/terminal_lifecycle.py | Orchestrate launch, wait, readiness evaluation, loss detection, reconnect and bounded recovery | Direct process/window/input APIs or vendor-specific implementation |
| ports/desktop_port.py | Declare application-facing contracts for desktop observation capabilities actually required | Platform implementation or MT5-specific policy |
| ports/terminal_port.py | Declare terminal observation and supported non-trading UI capability contracts | Concrete terminal implementation or trading/order APIs |
| ports/input_port.py | Declare explicit, bounded mouse/keyboard interaction contracts | OS implementation or semantic chart geometry |
| contracts/interaction.py | Define typed, platform-neutral observations, input commands/results, coordinate frames and explicit uncertainty states | OS calls, image algorithms, persistence or a generic dumping ground |

## Interaction ownership

| File | Exclusive responsibility | Must not own |
|---|---|---|
| interaction/interaction_policy.py | Evaluate whether a proposed visual action is permitted and bounded | OS input execution or market decisions |
| interaction/action_sequence.py | Represent an ordered action sequence with preconditions and required post-action observations | Direct execution or assuming command submission equals success |
| interaction/visual_controller.py | Coordinate human-supervised visual interaction through injected ports | OS-specific input implementation, geometry algorithms or analysis |
| interaction/tool_selector.py | Select a verified MetaTrader drawing tool from an approved capability catalogue | Toolbar clicks, drawing geometry or unsupported tool assumptions |
| interaction/toolbar_navigation.py | Navigate the visible toolbar and report observed selection state | Deciding whether a drawing intent is geometrically valid |
| interaction/chart_navigation.py | Execute bounded visual chart navigation | Deciding analytical zoom/pan policy or interpreting market direction |
| interaction/coordinate_clicks.py | Validate coordinate-frame identity/freshness and dispatch a permitted click request | Pixel-to-price/time mathematics or direct OS calls |
| interaction/mouse_actions.py | Translate interaction-level mouse intents into input-port requests | Direct OS calls or semantic ownership |
| interaction/keyboard_actions.py | Translate interaction-level key intents into input-port requests | Direct OS calls, unrestricted shortcuts or trading commands |
| interaction/drawing_interactor.py | Execute approved visual steps of a drawing plan | Choosing the tool, computing drawing geometry or deciding object ownership |
| interaction/action_verification.py | Classify post-action observations as accepted, failed or unknown against expected state | Treating a successful input API return as proof of visual success |
| interaction/visual_recovery.py | Coordinate safe interaction-layer recovery after fresh observation | Blind retries, changing unknown/user-owned objects or application-level workflow policy |
| application/drawing_workflow.py | Orchestrate plan validation, authorization, execution request, independent verification and outcome recording | Direct mouse/keyboard or OS APIs |
| application/recovery_workflow.py | Decide and sequence recovery after reconciliation of observed and expected state | Blind retries or platform-specific implementation |

## Platform capability policy

- Domain, Application and platform-neutral Contracts are shared across supported platforms.
- Windows Desktop and Android are separate adapter targets. A capability is exposed only when the platform and target MetaTrader client can provide it and the behavior has passed relevant verification.
- The inspected branch tree contains adapters/desktop/ but no adapters/android/ path. This is an inventory finding, not proof that Android support is impossible. Android support must not be claimed until its adapter, capability profile, constraints and device-level tests exist.
- Do not assume desktop window discovery, global mouse/keyboard injection, focus control, process launch, screenshot capture or toolbar behavior has an equivalent Android implementation.
- Contracts describe capabilities and outcomes, not vendor or OS classes. Platform adapters must reject unsupported operations explicitly.
- Only one interaction transaction may own the input channel at a time. Focus, target-window identity, coordinate frame and observation freshness must be revalidated before input.
- Cancellation or failure must release held keys/buttons where the platform permits; inability to establish release state is an explicit uncertain outcome that blocks further input.
- No retry is allowed after an uncertain action until a fresh observation and reconciliation establish whether the original action took effect.

## Lifecycle, reliability and safety invariants

1. Application owns workflow deadlines, cancellation propagation, readiness decisions and recovery sequencing. Adapters enforce local operation timeouts and report timeout/partial/unknown outcomes.
2. Use monotonic time for deadlines and elapsed-time decisions; wall-clock timestamps are provenance, not timeout clocks.
3. Retries are bounded, apply only to transient and demonstrably idempotent operations, and follow reconciliation. Input actions that may have partially executed are not automatically retryable.
4. Launch requests use a configured executable path and argument vector, never an arbitrary shell string. Validate executable identity/path and arguments; prohibit shell execution.
5. A terminal process being alive, a window being visible, and a chart being ready are distinct states. Do not collapse them into one boolean health flag.
6. Readiness requires the dependencies and observations needed by the requested workflow to be fresh and valid. A stale screenshot, changed layout, lost focus or uncertain calibration blocks drawing.
7. No chart workflow may expose order submission, modification or closure. Trading remains manual; visual UI actions must be allowlisted to non-trading chart operations.
8. Logs and evidence must not expose credentials, account identifiers or sensitive broker/user data. Screenshot retention, access, redaction and deletion require an explicit policy.

## Test and acceptance ownership

- Unit tests cover pure policy, state transitions, coordinate freshness, validation and deterministic error classification without a live MT5 terminal or desktop session.
- Contract tests prove that each platform adapter honors platform-neutral ports, including unsupported capability and uncertain-result behavior.
- Component tests cover serialized input ownership, focus loss, held-input release, bounded execution, cancellation and action-sequence preconditions.
- Integration tests on supported real platforms verify window discovery/focus, capture provenance, input delivery and independent post-action observation. Mocks alone do not prove desktop integration.
- End-to-end tests verify the observe → plan → authorize → interact → observe → reconcile flow and prove that no trading order is submitted.
- Recovery tests cover process exit, delayed window appearance, focus loss, stale coordinates, timeout, cancellation, partial input and unknown post-action state.
- Performance/security tests cover bounded image dimensions/bytes, time/resource limits, sensitive-data redaction, executable allowlisting and denial of unsupported actions.
- Acceptance requires explicit accepted/failed/unknown outcomes; no operation is reported successful solely because an input command returned without an exception.

## Existing files

Existing files are not silently reassigned or deleted. Before implementation, every existing file must receive one exclusive responsibility, allowed/forbidden duties, dependencies, inputs, outputs and acceptance tests. Similar names do not imply shared ownership. Add files only for uncovered responsibilities that cannot be assigned cleanly to existing modules.

## Provisional overlap decisions

- adapters/metatrader/window_focus.py duplicates the platform-level focus responsibility already stated by adapters/desktop/window_observer.py. Do not implement both. Retain the desktop adapter as owner; inspect imports/references before deciding whether the MetaTrader path is deleted or repurposed.
- terminal_health.py and terminal_session.py must not maintain competing lifecycle state. Keep health-signal collection separate from session observation only if independent consumers and contracts justify it; otherwise consolidate.
- interaction/coordinate_clicks.py and adapters/desktop/mouse_controller.py are distinct only if the former owns freshness/frame validation and port dispatch while the latter owns low-level OS input.
- interaction/action_sequence.py, visual_controller.py, drawing_interactor.py and application/drawing_workflow.py must not each orchestrate the entire drawing lifecycle. Their ownership is respectively sequence representation, interaction coordination, drawing-step execution and application workflow orchestration.
- interaction/action_verification.py and vision observation adapters must not duplicate image interpretation: Vision produces observations; Interaction/Application compare observations with expected outcomes and classify acceptance.
- No Android adapter files are added in this phase. First define the required platform capability contract and validate actual target-device/MetaTrader constraints.

## Header policy

Python modules carry concise metadata, responsibility, forbidden duties, dependency boundary and acceptance intent. Project version is centrally managed; do not duplicate mutable version numbers across unrelated configuration files.
