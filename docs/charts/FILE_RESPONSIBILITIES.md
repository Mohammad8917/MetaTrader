# Chart File Responsibility Register

- Project: MetaTrader
- Document version: 0.4.63
- Python target: CPython 3.13–3.15; latest stable patch at review: 3.15.3; later stable feature series after full compatibility verification
- Author: mohamad hasanzadeh
- Repository: https://github.com/Mohammad8917/MetaTrader

This register defines exclusive ownership for every tracked Python source file, Python test file and non-Python repository file present at the recorded tree checkpoint. Responsibility assignment is an architecture/documentation decision only; it is not evidence that a module, feature, dependency, test or safety control is implemented.

## Normative product-specification authority

[CHART_DRAWING_ANALYSIS_SPECIFICATION.md](CHART_DRAWING_ANALYSIS_SPECIFICATION.md) is the single register for unresolved capability-level specification gaps. This document remains the exclusive authority for file/test ownership, inventory and responsibility boundaries. It must not duplicate the gap register's method-specific details. A responsibility row is incomplete as an implementation contract until it is traceable to the relevant gap/closure record, canonical types, allowed dependencies and executable acceptance tests.

The minimum ownership crosswalk is:

| Capability | Existing owner(s) | Required boundary |
|---|---|---|
| Chart identity/state/layout | `domain/charts/model/*`, `contracts/chart_state.py` | Domain owns invariants; Contract owns neutral boundary schemas; Vision supplies observations. |
| Chart geometry/calibration | `domain/charts/geometry/*`, `adapters/vision/coordinate_mapper.py` | Domain owns price/time geometry and transform semantics; Vision/Adapters own visual calibration evidence and pixel mapping; Interaction does not recalculate geometry. |
| Drawing constraints/plans/specifications/catalog | `domain/charts/drawing/*`, `contracts/drawing_plan.py` | One canonical tool specification/catalog; plans are deterministic and side-effect-free; no UI dispatch. |
| Drawing object identity/ownership/lifecycle | `domain/charts/lifecycle/*`, `domain/charts/registry/object_registry.py`, `contracts/chart_objects.py` | Separate raw detection, normalization, matching, ownership, lifecycle decisions and persistence. Unknown/user-owned objects are protected. |
| Semantic drawing-tool choice | `domain/charts/drawing/planning.py`, `domain/charts/drawing/constraints.py` | Domain planning maps an eligible finding/intent plus validated market context to one canonical tool ID and side-effect-free plan; constraints validate the proposed intent/plan. Neither owns runtime support or UI behavior. |
| Runtime drawing capability | `contracts/drawing_capabilities.py` (approved future), `adapters/metatrader/analytical_tool_adapter.py`, `interaction/tool_selector.py` | Contract owns neutral per-operation capability records; MetaTrader adapter owns build-specific mapping and evidence disposition; selector only matches the already chosen canonical tool to a SUPPORTED capability. No semantic market/tool choice in Interaction. |
| Visual interaction | `interaction/*`, `ports/input_port.py`, platform input adapters | Policy, sequence representation, dispatch and receipt validation remain separate; serialized, bounded, allowlisted, non-trading actions only. |
| Drawing workflow and recovery | `application/drawing_workflow.py`, `application/recovery_workflow.py` | Application owns lifecycle orchestration; recovery follows fresh observation and reconciliation; no blind retry. |
| Visual evidence | `adapters/vision/*`, `contracts/visual_frame.py`, `contracts/vision_observations.py`, `application/market_observation.py` | Vision emits provenance-bearing candidates; Application validates observation envelopes; no fabricated market truth or hidden source. |
| Specialist market analysis | `domain/analysis/*`, `contracts/analysis.py` | Each specialist owns one evidence transformation/policy; inputs are validated and provenance-bearing; no I/O, pixels, drawing or execution. |
| Analysis coordination | `intelligence/analysis_engine.py`, `intelligence/timeframe_analyzer.py`, `intelligence/decision_engine.py` | Coordination only; Domain retains calculations, alignment and conflict rules; preserve uncertainty and lineage. |
| Analysis/drawing use cases | `application/analysis_workflow.py`, `application/drawing_workflow.py` | Orchestrate accepted observations, policy and workflow; do not duplicate Domain logic or perform concrete I/O. |
| Evidence persistence | `storage/*`, repository Ports and Contracts | Persist evidence and lifecycle records; storage does not decide analytical truth, drawing intent or ownership. |

If a proposed requirement has no unambiguous owner, record it as an unresolved specification gap before creating a new file. If two rows claim the same decision or calculation, resolve the overlap before implementation. This crosswalk does not authorize implementation and does not change any existing source file.


**Current inventory checkpoint (2026-12-27):** 198 product Python source files remain; all 198 have an assigned responsibility and none remain in the unresolved queue (100% responsibility allocation). Six approved future files are listed but are not yet present in the source tree. The first five consolidation removals are recorded in [ADR-0002](../adr/ADR-0002-remove-unconsumed-duplicate-placeholders.md); the six removals and eight retained decisions from the 14-file queue are recorded in [ADR-0003](../adr/ADR-0003-resolve-broker-and-observation-responsibilities.md). Counts exclude removed files and future files.

| File | Exclusive responsibility | Must not own |
|---|---|---|
| domain/charts/model/chart_identity.py | Stable chart identity | Screen detection, terminal access |
| domain/charts/model/chart_state.py | Immutable observed-state model | Observation and persistence |
| domain/charts/model/chart_layout.py | Logical chart regions | Image recognition |
| domain/charts/model/subwindow.py | Subwindow domain model | Indicator calculations |
| domain/charts/geometry/scale.py | Axis scale/range/unit semantics; optional validated instrument precision/tick context without making Tick a prerequisite for continuous price calibration | OCR/pixel extraction, calibration fitting or implicit tick alignment |
| domain/charts/geometry/calibration.py | Pure axis-specific calibration solution models and deterministic fitting from already-admissible typed pixel/value correspondences; retain stable source-evidence references and bind each solution to target/chart, frame, viewport identity/version, axis and coordinate-frame context | Anchor discovery/adjudication, raw OCR/detector payloads, screenshot processing, evidence-envelope acceptance, quality thresholds, coordinate application or UI actions |
| domain/charts/geometry/transform.py | Pure forward/inverse coordinate transforms that preserve unrounded values | Calibration observation, rounding-mode selection, price tick quantization, screen-pixel rounding or clicking |
| domain/charts/geometry/calibration_quality.py | Calibration quality policy | Screenshot processing |
| domain/charts/drawing/constraints.py | Drawing-intent validation | Market decisions and UI actions |
| domain/charts/drawing/planning.py | Sole semantic drawing-tool selection owner: map an eligible, validated finding/drawing intent and approved market context to one canonical tool ID and compile its side-effect-free plan | Runtime platform/build capability, UI selection/activation, interaction sequencing, mouse/keyboard execution or market analysis formulas |
| domain/charts/lifecycle/ownership.py | Object ownership policy | Object discovery or mutation |
| domain/charts/lifecycle/change_detection.py | State-difference classification | Polling and recalibration |
| contracts/chart_state.py | Platform-neutral boundary data schemas for chart snapshots and state-classification results | Domain invariants/policies, Ports/Protocols, workflow orchestration or concrete adapters |
| contracts/chart_objects.py | Observed/intended drawing-object boundary data with identity, ownership evidence, confidence and provenance | Generic OCR/candle candidates, pixel detection, matching or lifecycle decisions |
| contracts/drawing_plan.py | Drawing-plan boundary contract | Geometry implementation |

## Desktop, terminal and platform boundaries

These are architectural ownership decisions for existing paths, not claims that placeholder modules already implement the behaviors.

| File | Exclusive responsibility | Must not own |
|---|---|---|
| adapters/desktop/screen_capture.py | Implement the Windows Desktop visual-frame acquisition capability and attach validated capture metadata | Shared capture policy, OCR, chart interpretation, calibration or persistent storage |
| adapters/desktop/process_controller.py | Future Windows Desktop implementation of the bounded `ports/process_port.py` process-start capability, using structured arguments and explicit executable policy; neither file is materialized yet | MetaTrader-specific configuration, terminal readiness, window discovery/focus, arbitrary shell/command execution or trading operations |
| adapters/desktop/window_observer.py | Discover desktop windows and observe window identity, focus state and geometry | MT5 chart semantics, terminal readiness policy, drawing decisions |
| adapters/desktop/mouse_controller.py | Execute authorized low-level mouse input and report execution/uncertainty | Coordinate meaning, drawing geometry, tool selection, ownership or verification |
| adapters/desktop/keyboard_controller.py | Execute allowlisted low-level key input with bounded duration and safe key release | Tool selection policy, trading commands, focus policy or market analysis |
| adapters/metatrader/terminal_launcher.py | Resolve terminal-specific launch configuration and, when implemented, translate it into a request for the approved future platform process capability | Direct OS process management in Application, arbitrary shell execution, order execution |
| adapters/metatrader/terminal_session.py | Observe and normalize MetaTrader-specific session state through ports | OS window focus, input execution, final workflow readiness decisions |
| application/terminal_lifecycle.py | Orchestrate optional launch requests through the approved future `ports/process_port.py` once implemented, plus bounded waits, independent readiness evaluation, loss detection and bounded recovery | Direct process/window/input APIs or vendor-specific implementation |
| ports/desktop_port.py | Declare callable desktop target/window observation Protocols only; use simple signature types or already-approved neutral identifiers for inputs/results | Request/result schema ownership, shared frame capture, platform implementation or MT5-specific policy |
| contracts/process.py | Own platform-neutral process-start request/result/status/error data, including executable identity, structured arguments, deadlines, cancellation and explicit uncertain outcomes | Callable Protocols, OS APIs, terminal readiness policy or arbitrary command execution |
| ports/process_port.py | Declare only the callable, narrow, bounded process-start Protocol; consume/return canonical `contracts/process.py` types | Request/result/status schema ownership, OS implementation, terminal configuration, window/focus observation, shell strings or trading operations |
| contracts/terminal.py | Own platform-neutral terminal identity, session observations, readiness evidence and declared non-trading capability data | Process-start data, callable Protocols, OS/MT5 types, workflow orchestration or trading operations |
| ports/visual_observation_port.py | Declare the shared callable Protocol for bounded visual-frame acquisition; consume/return `contracts/visual_frame.py` types | Frame metadata/payload schema ownership, window enumeration/focus mechanics, pixel-processing algorithms, OS/vendor types or terminal-specific policy |
| ports/terminal_port.py | Declare callable terminal-session observation and explicitly enumerated non-trading capability Protocols; consume/return canonical `contracts/terminal.py` data | Terminal data-schema ownership, process launch, concrete terminal implementation, MT5 hidden APIs or trading/order operations |
| ports/input_port.py | Declare callable mouse/keyboard dispatch Protocols only; consume/return canonical `contracts/interaction.py` types | Command/result schema ownership, OS implementation or semantic chart geometry |
| contracts/interaction.py | Define bounded platform-neutral mouse/keyboard commands and dispatch receipts, including partial/unknown/release states | OS calls, chart-object schemas, drawing-plan semantics, image observations or semantic verification |

## Process-launch boundary decision

The process-launch boundary is an approved architectural addition, not an implemented capability. Its four future files are `contracts/process.py` (data schemas), `ports/process_port.py` (callable Protocol only), `adapters/desktop/process_controller.py` (Windows process implementation) and `contracts/terminal.py` (terminal/session data schemas). Do not create empty placeholders. Implement them only with typed request/result/status/error data, Protocol conformance, executable allowlisting, structured argument handling, bounded execution, cancellation, explicit unsupported/denied/failed/uncertain states, and contract/adapter tests. Process start, process presence, window readiness, terminal-session readiness and chart readiness must remain distinct states. The existing `adapters/metatrader/terminal_launcher.py` remains the MetaTrader-specific configuration adapter and delegates process creation; `application/terminal_lifecycle.py` coordinates the workflow. Android process launch is not claimed and requires a separate capability implementation plus real-device verification.

## Vision ownership

| File | Exclusive responsibility | Must not own |
|---|---|---|
| adapters/vision/chart_detector.py | Classify chart presence/type candidates from visual evidence | Outer bounds, inner viewport, OCR or readiness |
| adapters/vision/chart_region_detector.py | Detect outer chart-pane bounds | Chart classification or internal layout |
| adapters/vision/chart_layout_reader.py | Segment internal chart regions | Outer pane bounds, final viewport bounds or axis semantics |
| adapters/vision/chart_viewport_detector.py | Detect drawable plot viewport bounds | Outer chart detection or price/time calibration |
| adapters/vision/chart_text_reader.py | Generic OCR text candidates with pixel bounds and confidence | Semantic interpretation or specialized scale fitting |
| adapters/vision/price_axis_reader.py | Extract visible price labels and pixel positions | Time axis, scale mathematics or transforms |
| adapters/vision/chart_scale_reader.py | Sole composition owner for price- and time-axis observations from the same frame/region | OCR internals, axis extraction algorithms, scale mathematics or coordinate transforms |
| adapters/vision/scale_observer.py | No independent responsibility; consolidation candidate pending reference audit | A parallel scale/OCR extraction pipeline |
| adapters/vision/coordinate_mapper.py | Map image-local pixels to captured screen pixels | Price/time transforms or input dispatch |
| adapters/vision/candle_detector.py | Detect candle-shaped pixel candidates | OHLC truth, market interpretation or chart-object lifecycle |
| adapters/vision/object_detector.py | Detect non-candle drawing-object pixel candidates | Canonical identity, ownership, matching or mutation |
| adapters/vision/toolbar_detector.py | Detect visible toolbar control candidates | Tool choice, activation or clicking |
| adapters/vision/screenshot_quality.py | Measure raw image suitability and report quality evidence | Chart readiness or drawing authorization |

## Approved minimum Vision contract additions

The consumer-boundary audit identified two missing, shared contracts. These are approved architectural additions; implementation status is recorded below. Do not create empty placeholder files. Each contract requires typed schemas, validation and focused contract tests.

| Required file | Exclusive responsibility | Owner/consumers | Dependency effect | Acceptance criteria |
|---|---|---|---|---|
| `contracts/visual_frame.py` | Platform-neutral frame identity/metadata plus one immutable pixel payload represented as `bytes`: frame ID, timezone-aware capture instant, monotonic capture reference/timebase, target/display association, dimensions, pixel format, color space, row stride, orientation/rotation, image origin, crop and image-local-to-screen mapping | Contract owner for metadata and payload value/lifetime; consumed by `ports/visual_observation_port.py`, capture adapters, Vision adapters and `application/market_observation.py` | The capture adapter creates one immutable byte snapshot and transfers ownership when publishing the completed frame. A bounded copy at this boundary is permitted; borrowed mutable buffers, `memoryview`, native handles, Pillow/OpenCV/NumPy objects and OS/vendor types are forbidden. The Port owns callable acquisition only, not the schema or pixel processing. | Implemented as immutable `VisualFrame`, `FrameCrop` and descriptive `ImageToScreenMapping` values with contract tests. Current accepted layouts are `GRAY8`, `RGB8`, `BGR8`; row padding is explicit. Profile-specific size/in-flight ceilings, capture cancellation, adapter conformance and real-platform semantics remain unproven and are not implied. |
| `contracts/vision_observations.py` | Typed, platform-neutral Vision result schemas sharing frame provenance, pixel-coordinate primitives, confidence/uncertainty and explicit partial/unknown states; includes distinct typed records for chart/region/layout/viewport, text and axis-label, candle, drawing-object, toolbar and image-quality observations | Contract owner for Vision outputs; produced by `adapters/vision/*`, accepted/orchestrated by `application/market_observation.py`, then explicitly mapped/validated before Domain use | Depends on `contracts/visual_frame.py`; no dependency from Domain back to Contracts or concrete Vision libraries. No detector-specific files are added initially. | Each result type preserves its actual evidence and frame reference; text remains raw unless separately parsed; candle candidates never imply OHLC truth; drawing candidates never imply identity/ownership; confidence meaning and uncertainty are explicit; partial, clipped, unreadable, unsupported and failed outcomes remain distinguishable; no generic untyped payload substitutes for typed variants. |

Addition control:
- These two files are the minimum justified set. Do not create one contract file per detector unless a later audit proves a genuinely independent external contract and consumer.
- Do not put pixel-buffer implementation, OCR engine objects, NumPy arrays, OpenCV objects, native handles or platform-specific display objects in either contract.
- Do not make `contracts/visual_frame.py` own capture operations; `ports/visual_observation_port.py` owns the shared callable capture boundary and platform-specific capture adapters own capture mechanics. `ports/desktop_port.py` remains limited to desktop window/target observation.
- Do not make `contracts/vision_observations.py` own extraction algorithms, chart readiness, market interpretation, matching or calibration mathematics.
- The payload representation is implemented as one immutable `bytes` snapshot in `contracts/visual_frame.py`; the schema currently accepts `GRAY8`, `RGB8` and `BGR8` with explicit stride. Before implementing each concrete capture adapter, validate native-to-immutable copy count, cancellation/failure mapping and profile-specific memory/latency ceilings on that claimed platform. Windows evidence does not establish Android support.
- No implementation, runtime capability, test pass or platform support is claimed by approving these architectural additions.

## Approved shared visual-observation port addition

The platform audit confirmed that `ports/desktop_port.py` cannot be the shared capture port: its target discovery, focus and window geometry operations are desktop-specific, while Android has different lifecycle and capture permissions. A single platform-neutral capture boundary is therefore approved; do not create separate duplicate capture Protocols for Windows and Android.

| Required file | Exclusive responsibility | Consumers/implementations | Acceptance criteria |
|---|---|---|---|
| `ports/visual_observation_port.py` | Callable Protocol for requesting a bounded visual frame for an explicitly identified target/session, with deadline, cancellation and explicit supported/unsupported/inaccessible/partial/stale/failed outcomes. It references the canonical `contracts/visual_frame.py` schema and does not define metadata or payload ownership. | `application/market_observation.py`; implemented by platform-specific capture adapters, including a future Android adapter only after capability and device verification. Windows Desktop may use `adapters/desktop/screen_capture.py`. | Same Application use case can request a frame without importing OS APIs; unsupported capabilities fail explicitly; frame identity and immutable payload provenance are preserved; operations are bounded/cancellable; the Port does not duplicate payload schema or capture mechanics. |

Boundary changes:
- `ports/desktop_port.py` is narrowed to desktop target/window discovery, focus and geometry observation. It is not the cross-platform frame-capture Protocol.
- `ports/visual_observation_port.py` is the only shared capture callable boundary. Do not create `android_visual_port.py`, `windows_capture_port.py` or one capture Protocol per detector.
- `adapters/desktop/screen_capture.py` implements the Windows-specific capture mechanics behind the shared port; no Android implementation is implied.
- `contracts/visual_frame.py` now owns platform-neutral metadata and an immutable `bytes` payload snapshot. The adapter must create and publish the completed snapshot; no borrowed-buffer lease, memoryview, native handle or image-library object crosses the Contract boundary. A single bounded copy is allowed only when needed to establish immutable ownership. Exact dimensions/stride/byte and in-flight limits remain profile-specific and must be measured before implementing each capture adapter.

## Vision contract boundary and unresolved items

- `contracts/chart_objects.py` is limited to observed/intended drawing-object boundary data. It is not a universal container for every Vision result.
- `candle_detector.py` produces image-derived candle candidates, not authoritative OHLC candles and not drawing-object identities. Do not route these candidates through `contracts/market_data.py` or `contracts/chart_objects.py` merely because those contracts already exist.
- `chart_text_reader.py`, `price_axis_reader.py` and `time_axis_reader.py` produce OCR/axis candidates with pixel positions, confidence and frame provenance. `contracts/analysis.py` is for analysis findings, not raw visual observations.
- The detector source files remain architectural docstrings only; no executable detector-to-contract-to-workflow call chain or typed consumer implementation was found. The two implemented Contracts close the schema ownership gap but do not claim a working pipeline.
- `market_observation.py` coordinates and accepts observation envelopes; it must not become the owner of detector-specific schemas.
- No shared callable Vision-inference Port is currently approved or implemented. The frame-acquisition Port is not a substitute: before executable Application orchestration, identify the concrete Vision consumer boundary and decide whether one shared typed Vision Port is required. Do not create per-detector Ports or let Application import concrete `adapters/vision/*` implementations.
- `ports/visual_observation_port.py` owns the shared callable frame-acquisition boundary; `contracts/visual_frame.py` owns frame metadata plus immutable payload value/lifetime semantics; platform adapters own capture mechanics and snapshot creation. `ports/desktop_port.py` owns desktop-only window/target observation.
- `contracts/chart_state.py` is a data-schema boundary only. The Domain chart-state model owns canonical invariants; `chart_state_workflow.py` owns comparison/readiness orchestration; no Protocol or callable operation belongs in the contract module.

## Domain chart verification and registry ownership

| File | Exclusive responsibility | Must not own |
|---|---|---|
| domain/charts/lifecycle/object_detection.py | Validate and normalize structured candidates already produced by Vision | Pixel-level detection or OCR |
| domain/charts/lifecycle/matching.py | Match intended drawings to normalized observed objects and consume optional deterministic duplicate-group results | Image detection, ownership policy or mutation |
| domain/charts/lifecycle/drawing_verification.py | Verify one drawing object's semantic and geometric correctness | Chart-wide invariants, screenshot processing or recovery |
| domain/charts/lifecycle/duplicate_detection.py | Pure deterministic grouping of duplicate/near-duplicate normalized chart-object observations, preserving ambiguity for matching.py | Pixel detection, intended-to-observed matching, ownership, destructive winner selection, mutation or persistence |
| domain/charts/verification/visual_verifier.py | Verify operation-scoped chart-level invariants against before/after snapshots | Per-object geometry verification or ongoing readiness |
| application/chart_state_workflow.py | Classify chart state changes and readiness from accepted observations | Operation-specific before/after verification |
| domain/charts/lifecycle/reconciliation.py | Classify intended-versus-observed lifecycle discrepancies | Re-running matching or orchestrating recovery |
| domain/charts/lifecycle/object_recovery.py | Pure domain decision whether a specific operation is safe to resume | Recovery sequencing or retries |
| domain/charts/drawing/specifications.py | Canonical schema for each drawing tool: stable ID, family, anchor semantics, static property schema/defaults, declarative shared-constraint references and whether each anchor requires tick alignment with a reference to its permitted policy | Constraint evaluation, family geometry algorithms, executing tool-specific quantization, catalog registration or runtime platform mapping |
| domain/charts/drawing/drawing_tool_catalog.py | Single canonical catalog composition and lookup | Tool geometry or runtime support claims |

## MetaTrader visual-adapter ownership

| File | Exclusive responsibility | Must not own |
|---|---|---|
| adapters/metatrader/analytical_tool_adapter.py | Sole platform-specific capability-evidence assembler: map canonical tool IDs and operation IDs to exact build/profile UI capabilities; reconcile visible availability, activation and independent operation read-back evidence into neutral per-operation dispositions | Market-aware semantic tool choice, geometry, toolbar pixel detection, UI sequencing/dispatch, object ownership or semantic drawing verification |
| adapters/metatrader/chart_object_adapter.py | Mechanically translate neutral chart-object boundary data to/from the visual adapter representation | Object detection, hidden MT5 object APIs, matching or semantic verification |

## Interaction ownership

| File | Exclusive responsibility | Must not own |
|---|---|---|
| interaction/interaction_policy.py | Evaluate whether a proposed visual action is permitted and bounded | OS input execution or market decisions |
| interaction/action_sequence.py | Immutable ordered composition of typed interaction commands and preconditions | Dispatch, drawing-plan semantics, image observation or visual verification |
| interaction/visual_controller.py | Sole owner of serialized input transactions, pre-dispatch checks, dispatch and held-input cleanup | Tool selection, plan compilation, semantic verification, OS implementation or recovery decisions |
| interaction/tool_selector.py | Resolve the canonical tool ID already chosen by Domain planning against a supplied, current `contracts/drawing_capabilities.py` profile; return only an operation-specific SUPPORTED capability | Market/regime/finding interpretation, semantic tool choice, toolbar detection/activation, geometry, dispatch or unsupported capability assumptions |
| interaction/toolbar_navigation.py | Navigate the visible toolbar and report observed selection state | Deciding whether a drawing intent is geometrically valid |
| interaction/chart_navigation.py | Execute bounded visual chart navigation | Deciding analytical zoom/pan policy or interpreting market direction |
| interaction/coordinate_clicks.py | Validate target/frame freshness and create a typed screen-pixel click command | Coordinate transforms, OS calls or command dispatch |
| interaction/mouse_actions.py | Translate interaction-level mouse intents into input-port requests | Direct OS calls or semantic ownership |
| interaction/keyboard_actions.py | Translate interaction-level key intents into input-port requests | Direct OS calls, unrestricted shortcuts or trading commands |
| interaction/drawing_interactor.py | Compile a validated drawing plan into an ordered interaction sequence | Plan validation, capability truth, toolbar detection, input dispatch or semantic verification |
| interaction/action_verification.py | Validate interaction dispatch receipts, command correlation/order and held-input release state only | Screenshot interpretation, chart-object matching or semantic drawing verification |
| application/drawing_workflow.py | Sole owner of the drawing use-case lifecycle: authorization, plan, execution request, fresh observation, reconciliation and outcome | Direct mouse/keyboard, OS APIs or duplicate lifecycle orchestration in chart_workflow |
| application/recovery_workflow.py | Sole owner of application-level recovery decisions after fresh observation and domain reconciliation | Input-release mechanics, matching algorithms, blind retries or platform-specific implementation |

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

- `terminal_session.py` is currently docstring-only and is assigned the terminal-specific observation boundary; no runtime observation is implemented. `application/terminal_lifecycle.py` owns readiness/lifecycle coordination. A separate terminal-health module was removed because it had no distinct signal source, contract or consumer and would duplicate these owners.
- `interaction/coordinate_clicks.py` is the coordinate-provenance validation gate; `interaction/mouse_actions.py` compiles pointer intents into Contract commands; `adapters/desktop/mouse_controller.py` performs low-level OS input. `coordinate_clicks.py` must not compile a second click command.
- interaction/action_sequence.py, visual_controller.py, drawing_interactor.py and application/drawing_workflow.py must not each orchestrate the entire drawing lifecycle. Their ownership is respectively sequence representation, interaction coordination, drawing-step execution and application workflow orchestration.
- interaction/action_verification.py validates only interaction-dispatch receipts; Domain drawing_verification checks semantic/geometric correctness, and Application drawing_workflow owns the verification lifecycle. Vision only supplies observations.
- No Android adapter files are added in this phase. First define the required platform capability contract and validate actual target-device/MetaTrader constraints.
- adapters/vision/scale_observer.py has no separate extraction responsibility while chart_scale_reader composes price_axis_reader and time_axis_reader; inspect references before removal.
- domain/charts/lifecycle/duplicate_detection.py is retained as a distinct pure duplicate-grouping helper; `matching.py` is its intended consumer of grouped results. It must not become a second general matching engine.
- ports/input_port.py owns the callable Protocol boundary; contracts/interaction.py owns the command/result data schemas. Neither may redeclare the other's types.

## Temporal and multi-timeframe analysis ownership

The following records define the temporal and multi-timeframe analysis boundaries. They describe intended ownership, not implemented capability or verified data availability.

| File | Exclusive responsibility | Must not own |
|---|---|---|
| domain/market_data/temporal.py | Canonical timezone-aware instant, interval, ordering and deterministic age semantics | Clock access, scheduling, market calendars, candle invariants or cross-timeframe alignment |
| domain/market_data/candle.py | One instrument/timeframe OHLCV bar and its value/provenance invariants | Candle acquisition, OCR, freshness policy or multi-timeframe interpretation |
| domain/market_data/data_freshness.py | Pure freshness classification from explicit timestamps, reference instant and thresholds | Clock access, polling, per-timeframe state transitions or market-session calendars |
| domain/market_data/market_session.py | Session intervals and calendar-based session membership using supplied timezone-aware instants/calendar data | Calendar acquisition, generic temporal primitives, freshness thresholds or order timing |
| domain/market_state/timeframe_state.py | Current accepted state, continuity and synchronization facts for one timeframe stream | Generic freshness policy, acquisition, scheduling, alignment algorithms or cross-timeframe conflict policy |
| domain/analysis/multi_timeframe.py | Aggregate model, participating timeframe identities, completeness and provenance invariants | Per-timeframe analysis, temporal alignment or agreement/conflict resolution |
| domain/analysis/multi_timeframe_alignment.py | Pure alignment of already validated candle/analysis windows across timeframes | Candle invariants, analysis formulas, acquisition or precedence/conflict policy |
| domain/analysis/timeframe_reconciliation.py | Agreement, divergence and unresolved-conflict classification for aligned findings | Alignment, aggregate completeness, per-timeframe analysis or trading execution |
| intelligence/timeframe_analyzer.py | Coordinate independent analysis of eligible timeframe inputs and delegate Domain aggregation/alignment/reconciliation | Data acquisition, chart OCR, temporal semantics, Domain policy or application lifecycle |
| application/market_observation.py | Acquire and validate one provenance-bearing visual observation envelope for one requested chart/frame | Multi-frame acquisition orchestration, chart timeframe switching, cross-frame state history or analysis |
| application/analysis_workflow.py | Own the Application boundary for loss-preserving conversion of neutral `contracts/analysis.py` finding DTOs into canonical Domain finding values and mapping Domain pairwise assessments into neutral `PairwiseDependencyOutcome` DTOs using explicit workflow comparison/policy identity | Domain formulas/policy, Contract schema ownership, acquiring frames, timeframe UI switching, hidden market-data access, drawing or trading |
| intelligence/analysis_engine.py | Top-level coordination of focused analyses for one accepted market snapshot | Duplicating timeframe analysis, alignment/reconciliation, acquisition or persistence |
| adapters/vision/time_axis_reader.py | Extract visible time/date label candidates, pixel positions, confidence and provenance from a chart frame | Price-axis extraction, timezone interpretation, candle timestamp reconstruction or transforms |
| contracts/market_data.py | Platform-neutral schemas for normalized market observations, units, timeframe, provenance and explicit result states | Domain invariants, data acquisition, analysis formulas or storage schemas |
| ports/market_data_port.py | Declare read-only callable Application Protocols for a separately approved market-data source; consume/return canonical `contracts/market_data.py` types | Market-data request/result schema ownership, Domain dependency, concrete acquisition, MetaTrader hidden APIs/IPC/bridge or order operations |
| adapters/metatrader/market_data_reader.py | No adapter capability is approved by this register; source and visual-only compatibility review is required before assigning implementation ownership | Any assumed MetaTrader API/MQL5 bridge, terminal memory/IPC or undocumented data path; no implementation claim is implied |

Boundary clarifications:

- `temporal.py` defines what timestamps and intervals mean; `data_freshness.py` evaluates age against explicit policy; `timeframe_state.py` records the accepted state of one timeframe stream; `market_session.py` interprets supplied calendar/session data. These responsibilities are related but not interchangeable.
- `time_axis_reader.py` observes visible chart labels only. It does not create authoritative candle timestamps or infer hidden market data.
- `timeframe_analyzer.py` orchestrates independent timeframe analysis; Domain modules own aggregation, alignment and reconciliation policies. `analysis_engine.py` remains the top-level coordinator and must delegate rather than duplicate those policies.
- A read-only port does not authorize a concrete source. The MetaTrader market-data adapter remains unresolved until its source is proven compatible with the project's visual-only boundary and explicitly approved. No hidden terminal API, MQL5 bridge, memory/IPC or order capability is permitted by implication. The current Application boundaries describe acquisition of one visual observation and analysis over observations already supplied; they do not yet establish a verified workflow for switching the terminal among timeframes and collecting a complete multi-timeframe visual snapshot. Before implementation, determine whether the existing analysis_workflow can orchestrate repeated market_observation requests through an explicitly contracted visible-UI timeframe-selection capability, or whether a distinct use case is justified. Do not silently assume either behavior.
- Time-related tests that remain empty are not evidence of verification. In particular, `tests/unit/test_multitimeframe_alignment.py` must receive a dedicated test-design review before implementation; this register does not claim that alignment behavior has been tested.


## Domain analysis ownership

The analysis modules are separate only where they own distinct evidence transformations or domain policies. They must consume normalized, provenance-bearing observations; none may read pixels, acquire hidden market data, perform I/O, or execute trades.

| File | Exclusive responsibility | Must not own |
|---|---|---|
| domain/analysis/market_structure.py | Classify validated swing points and structural sequences; own structural range/balance, structural breaks/breakouts and retest findings derived from validated swing/price structure | Pixel/candle detection, volatility measurement, trend-strength scoring, final regime classification, final reversal confirmation, market-bias conclusions or scenario composition |
| domain/analysis/trend_analysis.py | Assess trend direction, persistence, strength and explicit invalidation; emit trend weakening/failure evidence consumed by composite reversal-candidate assessment | Swing extraction, structural range/balance or retest ownership, momentum measurement, market-bias aggregation, final reversal/regime classification or trade execution |
| domain/analysis/market_bias.py | Classify directional market bias from independently produced trend, structure and context findings | Recomputing source analyses, resolving evidence conflicts or issuing orders |
| domain/analysis/momentum.py | Measure and classify momentum from normalized price/volume series with explicit lookback and units | Trend/market-bias ownership, volatility regime classification or signal execution |
| domain/analysis/volatility.py | Measure realized/range volatility and volatility expansion/contraction from validated series | Structural range/balance classification, market-regime policy, risk sizing, stop placement or market-data acquisition |
| domain/analysis/price_action.py | Classify local candle/price-behavior formations and sequences from normalized OHLC observations | Pixel candle detection, multi-swing chart formations or named chart-pattern catalog ownership |
| domain/analysis/chart_patterns.py | Classify multi-swing chart formations from validated structural pivots and price geometry | Pixel detection, raw candle extraction or generic price-action classification |
| domain/analysis/support_resistance.py | Derive and represent support/resistance levels or zones from validated price/structure evidence, including strength and invalidation evidence | Supply/demand methodology, liquidity-sweep classification or drawing execution |
| domain/analysis/supply_demand.py | Derive supply/demand zones using explicit displacement/base/mitigation evidence and preserve source provenance | Generic support/resistance policy, liquidity pools/sweeps or chart drawing |
| domain/analysis/liquidity.py | Identify liquidity pools, equal-high/low clusters and sweep/reclaim evidence from validated price structure | Generic support/resistance zoning, hidden order-book claims or broker data acquisition |
| domain/analysis/entry_exit_levels.py | Calculate candidate analytical entry/exit price levels from explicit scenario/rule inputs with instrument tick semantics | Scenario lifecycle/composition, user authorization, risk approval or order placement |
| domain/analysis/finding.py (new, approved) | Canonical immutable Domain finding value model: finding/claim identity, method/measure references, source/evidence lineage, temporal scope, provenance completeness and specialist confidence metadata | Contract DTO ownership, specialist formulas, pairwise dependence policy, conflict resolution, persistence or confidence calibration |
| domain/analysis/analysis_conflicts.py | Classify contradictions and incompatible claims among specialist findings within the same instrument/timeframe/reference scope, preserving both sources, lineage and uncertainty | Cross-timeframe reconciliation, temporal alignment, selecting a winning timeframe, recomputing findings or silently discarding conflicts |
| domain/analysis/confluence.py | Sole Domain owner of ANA-03 lineage-dependence classification and independent-contribution eligibility; apply the versioned policy and aggregate only eligible compatible findings while preserving lineage/coverage | Same-scope or cross-timeframe conflict resolution, specialist confidence calibration, evidence-manifest/reference correlation, persistence, an unvalidated statistical correlation model, final scenario lifecycle or trading decisions |
| domain/analysis/scenario.py | Compose a reviewable market scenario from existing findings, candidate levels, trigger conditions and invalidation criteria | Recomputing entry/exit levels, generating source findings, risk authorization or execution |
| intelligence/decision_engine.py | Coordinate approved analysis outputs into a traceable, human-reviewable conclusion while preserving conflicts, uncertainty and missing evidence | Domain calculations, acquisition, autonomous trading decisions, order submission or modification |

Boundary clarifications:
- `market_structure.py` owns structural range/balance, structural breaks/breakouts and retest findings from validated swing/price structure. `volatility.py` supplies volatility evidence only; low volatility/compression alone cannot establish a range. `trend_analysis.py` supplies trend direction/strength/persistence and invalidation/failure evidence; `market_bias.py` classifies directional context from independently produced findings. These must not become competing trend/regime engines.
- A reversal candidate is a provisional composite hypothesis based on explicitly specified structural and trend evidence; no specialist may independently emit the final regime or assert a confirmed reversal. Preserve contradictory and insufficient evidence; final regime classification remains solely with `market_regime.py`.
- A reusable derived-measure formula has one canonical owner in an existing specialist. Method consumers reference its output/version rather than copying the formula. Method-local intermediate calculations stay local and are not promoted into a duplicate measure inventory. ANA-01 specifies specialist interpretation; ANA-02 inventories only independently reusable measures.
- `price_action.py` concerns local OHLC behavior; `chart_patterns.py` concerns multi-swing geometric formations. Both consume validated market data, never screenshot pixels.
- `support_resistance.py`, `supply_demand.py` and `liquidity.py` represent distinct analytical concepts. Their outputs may overlap spatially but must retain method, evidence and provenance; do not merge them into one generic "levels" result.
- `analysis_conflicts.py` classifies contradictions among findings that share the same instrument, timeframe and reference scope; it preserves every conflicting finding and does not choose a winner. `multi_timeframe_alignment.py` first establishes comparable windows; only then does `timeframe_reconciliation.py` classify agreement/divergence/conflict across timeframes under explicit, versioned role/precedence rules. Cross-timeframe conflicts must not be reclassified by `analysis_conflicts.py`, and neither owner may silently discard or resolve evidence without an approved policy.
- `confluence.py` is the sole Domain owner of the deterministic ANA-03 evidence-lineage/dependence policy and its application to independent-contribution eligibility. It must preserve each finding and lineage, distinguish shared primary origin, shared derivation, overlapping source windows/records and evidenced common causal inputs, and return INDEPENDENT, DEPENDENT or UNKNOWN with reason/evidence references. It does not own specialist confidence calibration, same-scope conflict classification, cross-timeframe reconciliation, evidence-manifest correlation/completeness or an unvalidated statistical correlation model. Only validated INDEPENDENT evidence may add independent-confirmation credit; DEPENDENT and UNKNOWN remain visible but cannot multiply independent support. Different specialist names, different formulas or disjoint windows do not prove independence. Statistical correlation requires a separately validated model and must not be conflated with source lineage.
- `entry_exit_levels.py` owns candidate-level calculation; `scenario.py` only composes those levels with triggers and invalidation. The current scenario module description must be aligned to this boundary.
- `decision_engine.py` is Intelligence coordination. It must not duplicate Domain calculations or cross-timeframe reconciliation, and it must not convert analysis into an order or automated trading instruction.
- All analytical outputs must preserve instrument identity, timeframe, source observation/frame references where applicable, calculation parameters, timestamps, confidence/uncertainty and partial/unavailable states. Price values must preserve exact tick-size semantics; no floating-point approximation may silently alter tradable price levels.
- These files are currently empty or contain only brief docstrings; the register records intended exclusive ownership, not implemented algorithms or verified analytical accuracy.


## Instrument, market-data and market-state ownership

These modules define normalized domain facts and their invariants. They do not authorize a data source. Any external metadata must be explicitly user-supplied, configured or separately approved; no hidden MetaTrader API, MQL5 bridge, terminal memory/IPC or broker-control channel is permitted.

| File | Exclusive responsibility | Must not own |
|---|---|---|
| domain/instruments/symbol_specification.py | Canonical instrument identity and intrinsic specification semantics, including price digits, tick size/value, contract units and explicit precision | Broker-specific limits, metadata acquisition or order execution |
| domain/instruments/instrument_catalog.py | Validated catalogue, canonical lookup and selection metadata for known instruments | Reading terminal UI, broker connections or deciding trading eligibility |
| domain/instruments/broker_constraints.py | Represent and validate source-labelled broker-specific instrument constraints such as minimum/maximum/step volume, stop/freeze distances and broker session restrictions | Broker connectivity, order submission, generic instrument invariants or metadata acquisition |
| domain/instruments/instrument_constraints.py | Pure cross-model compatibility policy for SymbolSpecification and BrokerConstraints, including instrument identity, units and precision/tick consistency | Repeating either model's field invariants, metadata acquisition, broker connectivity, order validation or execution |
| domain/instruments/trading_session.py | Instrument-specific session schedule definitions and exceptions supplied as validated calendar data | Clock access, calendar acquisition, generic temporal primitives or freshness classification |
| contracts/instruments.py | Platform-neutral boundary schemas for instrument specifications, broker constraints, source/provenance and explicit unknown/unavailable states | Domain invariants, broker SDK types, acquisition or storage schemas |
| ports/broker_metadata_port.py | Declare read-only callable Application Protocols for approved instrument/broker metadata; consume/return canonical `contracts/instruments.py` types | Instrument/broker data-schema ownership, broker login/session management, account context, orders, hidden MT5 APIs/IPC or Domain policy |
| domain/market_data/quote.py | One timestamped bid/ask quote observation with instrument, units and source provenance | Tick-stream aggregation, spread policy, acquisition or analysis |
| domain/market_data/tick.py | One ordered market tick observation with explicit event time, sequence/provenance and available price/volume fields | Quote aggregation, series storage or broker connectivity |
| domain/market_data/spread.py | Pure spread semantics and derivation from compatible bid/ask values with explicit price/tick units | Quote acquisition, instrument specification ownership or risk policy |
| domain/market_data/volume.py | Market-volume value semantics and explicit distinction between tick volume and real/traded volume where supplied | Volume acquisition, liquidity interpretation or assuming unavailable volume is zero |
| domain/market_data/price_series.py | Canonical price-series/source-record identities and ordered, instrument/timeframe-consistent validated price observations with continuity/provenance references | Data acquisition, analytical indicators or persistence |
| domain/market_data/data_integrity.py | Cross-record integrity checks such as ordering, duplicate sequence/timestamps, impossible transitions and structural gaps | Freshness thresholds, market-session calendars or completeness scoring |
| domain/market_data/quality.py | Completeness and value-validity assessment for a supplied market-data batch, preserving missing/invalid evidence | Freshness/age classification (owned by data_freshness.py), acquisition or repairing/synthesizing missing values |
| domain/market_state/market_regime.py | Canonical regime model, invariants and sole final classifier: classify time-bounded regime state from validated specialist findings (trend, structure, volatility, data quality/freshness and uncertainty) | Recomputing specialist measures/formulas, acquiring data, assembling snapshots, workflow orchestration, directional trade advice or trading decisions |
| domain/market_state/market_snapshot.py | Consistent point-in-time aggregate of validated instrument, price, timeframe, specialist findings and the already classified regime, with shared provenance | Acquiring data, recomputing specialist findings, classifying/reclassifying regime, persistence or workflow orchestration |

### Approved metadata and visible-terminal adapter responsibilities

These modules have assigned boundaries but are not active capabilities. No broker data source is approved by this register; visual adapters may use visible UI evidence only.

| File | Exclusive responsibility | Must not own |
|---|---|---|
| adapters/broker/broker_profile_reader.py | Normalize explicit, non-secret user-supplied broker profile configuration: display identity, region, timezone/calendar reference and symbol naming conventions | Credentials, account identifiers/balances, broker login/connectivity, order permissions, guessed metadata or terminal-hidden data |
| adapters/broker/instrument_specification_reader.py | Translate explicit user-supplied or separately approved read-only instrument facts into SymbolSpecification with exact units and provenance | MetaTrader UI observation, broker-specific restrictions, authentication, account data, hidden MT5 APIs/MQL5/IPC or orders |
| adapters/broker/market_session_reader.py | Acquire/normalize explicitly supplied or approved calendar intervals and provenance for Domain session models | Session membership semantics, instrument schedule policy, clock/scheduling, broker login or order timing |
| adapters/broker/symbol_rules_reader.py | Translate explicit user-supplied or approved broker-specific restrictions into BrokerConstraints with exact units/provenance | Intrinsic symbol precision/tick facts, cross-model policy, broker connectivity, orders or hidden MT5 data paths |
| adapters/metatrader/market_watch_reader.py | Extract visible Market Watch rows/cells from a provenance-bearing frame, retaining raw text, confidence and partial/unreadable states | Hidden terminal data, authoritative market-feed claims, UI navigation/input, market analysis or quote synthesis |
| adapters/metatrader/symbol_metadata_reader.py | Extract symbol specification fields only from an explicitly visible MetaTrader UI panel/dialog and preserve visual provenance | Hidden MT5 APIs/MQL5/IPC, opening/navigating dialogs, broker connectivity or broker-specific restrictions |

Boundary clarifications:
- `symbol_specification.py` owns instrument-intrinsic precision and tick semantics; `broker_constraints.py` owns broker/source-specific restrictions. A broker constraint must never overwrite canonical instrument facts.
- `instrument_constraints.py` owns only cross-model invariants requiring both `symbol_specification.py` and `broker_constraints.py` (instrument identity, units and precision/tick compatibility). Each model retains its own field-level invariants; no acquisition or order execution belongs here.
- `trading_session.py` is retained as a distinct instrument-calendar schedule model; `market_data/market_session.py` owns membership evaluation against supplied calendar intervals. Calendar acquisition and current-time access remain outside both.
- `trading_session.py` describes instrument-specific session schedules; `domain/market_data/market_session.py` evaluates membership in supplied session/calendar intervals; neither owns a wall clock or external calendar acquisition.
- `quote.py`, `tick.py`, `spread.py` and `volume.py` are distinct value semantics, not separate acquisition pipelines. `price_series.py` composes validated ordered records; it does not duplicate their invariants.
- `data_integrity.py` checks structural consistency across records; `quality.py` assesses completeness/value validity; `data_freshness.py` alone classifies age against explicit thresholds.
- `market_regime.py` alone owns the final regime classification policy and its output semantics; it consumes validated specialist findings and does not calculate their underlying trend/structure/volatility measures. `market_snapshot.py` only assembles the already classified, time-consistent facts and never classifies or reclassifies regime. `analysis_engine.py` coordinates eligible specialist execution but does not own regime policy. No other module may issue a competing final regime label.
- The broker metadata Port does not authorize an adapter. Broker/account connection and terminal-hidden data paths remain outside the project's visual-only/manual-only boundary unless a distinct source is explicitly approved; no such approval is implied here.


## Safety, application coordination, observability and persistence ownership

These modules support human-supervised analysis and visual chart interaction only. Risk calculations are informational validation of a proposed scenario; they never authorize or execute an order. Application workflows coordinate use cases, observability records evidence/events, and Storage persists approved records without owning their meaning.

| File | Exclusive responsibility | Must not own |
|---|---|---|
| application/chart_workflow.py | Route a chart-level request to specialist Application workflows and compose their returned statuses/references | Capture, analysis algorithms, drawing lifecycle, verification or recovery decisions |
| application/evidence_workflow.py | Coordinate evidence requirements, correlation, completeness and redaction before persistence | Capture mechanics, storage implementation or deciding action success |
| application/orchestrator.py | Dispatch explicitly initiated Application requests and propagate operation context, deadline, cancellation and correlation | Chart-specific workflows, Domain decisions or adapter mechanics |
| contracts/safety.py | Platform-neutral schemas for safety/risk assessment requests and results, including explicit rejected/unknown/partial states | Safety algorithms, authorization policy or execution methods |
| safety/action_guard.py | Evaluate explicit user authorization and required preconditions for consequential visual UI actions | Technical input allowlists, OS dispatch, market analysis or order execution |
| safety/manual_trading_policy.py | Enforce the invariant that trading remains manual and automated order submission/modification/closure is forbidden | UI dispatch, broker connectivity or trade execution |
| safety/entry_exit_validation.py | Validate proposed entry/exit values and their directional/price-unit/tick-alignment consistency | Deriving analytical levels, risk/reward calculation or execution |
| safety/risk_reward.py | Calculate risk distance, reward distance and ratio from explicit validated levels and instrument tick semantics | Selecting levels, recommending risk appetite or authorizing orders |
| safety/stop_loss.py | Validate and normalize a user/proposal-supplied stop-loss level and its relationship to the stated entry/invalidation | Inventing a stop level, risk authorization or order placement |
| safety/take_profit.py | Validate and normalize a user/proposal-supplied take-profit level and its relationship to entry/target semantics | Inventing a target, risk authorization or order placement |
| safety/scenario_validation.py | Validate structural completeness and consistency of a composed analytical scenario before human review | Recomputing analysis, calculating risk/reward or authorizing execution |
| safety/risk_validation.py | Orchestrate the independent entry/exit, stop-loss, take-profit and risk/reward checks into one explicit assessment | Duplicating their formulas, changing source levels or executing trades |
| observability/audit_trail.py | Append-oriented, tamper-evident audit records for security-relevant and consequential system activity | General debug logging, metrics aggregation or evidence binary storage |
| observability/event_log.py | Structured operational lifecycle events for diagnosis and traceability | Security audit policy, metric aggregation or storing screenshot payloads |
| observability/evidence_recorder.py | Record and associate operation/artifact identifiers and references for screenshots, observations, UI actions and verification outcomes | Analytical evidence-dependence classification, statistical correlation, evidence requirement orchestration, screenshot capture mechanics or repository implementation |
| observability/failure_recorder.py | Normalize and record failure/unknown outcomes with correlation and safe diagnostic context | Retrying/recovering operations, swallowing failures or storing secrets |
| observability/metrics.py | Expose bounded, low-cardinality operational measurements for performance/reliability | Business decisions, audit records or sensitive/high-cardinality user data |
| storage/analysis_repository.py | Persist and retrieve analysis reports/findings with provenance and linked evidence references | Analysis algorithms or deciding report validity |
| storage/drawing_repository.py | Persist intended and observed chart-drawing records and their lifecycle/version references | Drawing geometry, matching, ownership policy or verification decisions |
| storage/evidence_repository.py | Persist and retrieve evidence manifests, metadata and references with access/retention controls | Capturing screenshots or acting as an undifferentiated raw-image store |
| storage/screenshot_repository.py | Persist and retrieve bounded screenshot/frame artifacts as sensitive binary evidence with explicit retention/access metadata | Evidence acceptance, semantic observation interpretation or workflow orchestration |
| storage/market_data_repository.py | Persist and retrieve approved normalized market-data records with source/timeframe/provenance metadata | Market-data acquisition, freshness policy or analysis |
| storage/market_session_repository.py | Persist and retrieve approved market/instrument session-calendar definitions and versions | Calendar acquisition, clock access or session-membership policy |
| storage/scenario_repository.py | Persist and retrieve composed analytical scenarios and their source-finding references/version | Scenario construction, risk validation or execution |
| storage/session_repository.py | Persist and retrieve application/terminal session identity and lifecycle snapshots for audit/recovery context | Terminal process control, live readiness decisions or owning a second session state machine |

Boundary clarifications:
- Contracts own platform-neutral data schemas only; Ports own callable Protocols only. A Port must consume/return canonical Contract or Domain types and must not redeclare request, result, status or error models. Simple signatures may use primitives or existing stable identifiers; do not create a new Contract file solely to mirror every Port.
- Current source Docstrings still contain Protocol/data ownership drift that is not corrected in this documentation-only change: `ports/broker_metadata_port.py` and `ports/market_data_port.py` describe request/response data ownership inside Ports; `ports/terminal_port.py` describes terminal/session data contracts as Port-owned; `ports/desktop_port.py` describes request/result boundaries within the Port; and `ports/repository_port.py` describes typed persistence outcomes as Port-owned. Their source Docstrings must be aligned with this register when source-file documentation edits are authorized. Canonical data owners are `contracts/instruments.py`, `contracts/market_data.py`, future `contracts/terminal.py`, and the appropriate existing Domain/Contract types for desktop and persistence operations. Do not create a generic desktop or repository Contract merely to mirror a Port; add one only if a concrete shared data schema and independent consumer are demonstrated.
- `contracts/drawing_plan.py` owns request/result data only; the phrase “protocol types” in its current source Docstring must not be interpreted as permission to define a callable Protocol there.
- `action_guard.py` evaluates whether a specifically requested consequential visual action has the required human authorization and preconditions. `interaction/interaction_policy.py` separately enforces the technical allowlist and bounds of commands. Neither dispatches input.
- `manual_trading_policy.py` is the canonical manual-only invariant; `interaction/interaction_policy.py` owns technical input allowlisting/bounds; `action_guard.py` owns per-action human authorization/preconditions. The redundant empty `manual_execution_boundary.py` module was removed; architecture/security tests must prove these canonical controls remain effective.
- `terminal_session.py` owns MetaTrader-specific session observations and `terminal_lifecycle.py` owns readiness/lifecycle coordination. There is no separate terminal-health module or competing readiness state machine.
- `entry_exit_validation.py`, `risk_reward.py`, `stop_loss.py` and `take_profit.py` own narrow deterministic checks/calculations. `risk_validation.py` composes their results; it must not copy their formulas. All values are informational and for human review, not a recommendation to place an order.
- `scenario_validation.py` checks structural consistency of a composed scenario; `safety/risk_validation.py` checks numerical risk/level consistency. Neither owns the scenario model or source analysis.
- `application/evidence_workflow.py` decides when evidence is required and associates operation/observation/artifact identifiers; `observability/evidence_recorder.py` records event/evidence references; `storage/evidence_repository.py` persists manifests; `storage/screenshot_repository.py` persists raw screenshot artifacts. This correlation is identifier/reference association only, not analytical dependence or statistical correlation. These are separate only while these distinct consumers and data lifecycles remain.
- `audit_trail.py` is append-oriented security/audit evidence; `event_log.py` is operational event logging; `metrics.py` is numeric telemetry. Do not duplicate one event across all three without a defined correlation/retention policy.
- `storage/session_repository.py` persists snapshots; `application/terminal_lifecycle.py` owns lifecycle orchestration; terminal adapters observe platform state. Persistence must not become a second state machine.
- Repository modules must implement the narrow contracts in `ports/repository_port.py`; a repository file is not permission to add a new repository Protocol for every filename.
- `contracts/safety.py` carries typed boundary data only. Domain safety modules own their pure calculations and validation; Application owns authorization/workflow sequencing; adapters own no safety policy.


## Drawing-family, geometry, object-lifecycle and shared-contract ownership

The drawing-family modules define platform-neutral geometry/specifications only. They do not infer market meaning, inspect pixels, select toolbar tools, render UI, or execute mouse/keyboard actions.

| File | Exclusive responsibility | Must not own |
|---|---|---|
| domain/charts/drawing/analytical_tools.py | Shared taxonomy/composition contracts for multi-primitive analytical overlays and their component relationships | Family-specific formulas, market interpretation or runtime platform support |
| domain/charts/drawing/graphical_objects.py | Neutral taxonomy and genuinely shared metadata for primitive chart graphical-object categories | Family geometry, duplicate tool catalogues or MT5 enums |
| domain/charts/drawing/arrows.py | Arrow/marker anchor roles, direction vector and non-degenerate geometry | Buy/sell meaning, toolbar interaction or rendering |
| domain/charts/drawing/channels.py | Parallel/equidistant channel geometry and boundary/anchor validation | Market trend interpretation, pivot detection or generic drawing execution |
| domain/charts/drawing/elliott.py | User-declared Elliott wave point sequence, labels and structural annotation consistency | Automatic wave detection, forecasting or trade recommendations |
| domain/charts/drawing/ellipses.py | Ellipse geometry from explicit center/radius or bounding-anchor conventions | Rendering, pixel aspect correction or cycle/volatility interpretation |
| domain/charts/drawing/fibonacci.py | Two-anchor Fibonacci retracement ratios and tick-quantized level calculations | Three-anchor extensions, swing selection or market-derived signals |
| domain/charts/drawing/fibonacci_extensions.py | Three-anchor Fibonacci projection/extension geometry and tick-quantized levels | Retracement formulas, swing selection or target recommendations |
| domain/charts/drawing/gann.py | Explicitly normalized Gann angle/fan/grid geometric constructions | Predictive claims, implicit price/time normalization or market analysis |
| domain/charts/drawing/horizontal_lines.py | One-price horizontal line geometry with explicit finite/full-width extent | Support/resistance classification or level discovery |
| domain/charts/drawing/labels.py | Text-label content constraints, semantic tags and chart-coordinate anchor association | OCR, font rendering or text-box geometry |
| domain/charts/drawing/lines.py | Finite two-anchor straight-segment geometry | Rays, trendlines, special horizontal/vertical lines or channels |
| domain/charts/drawing/pitchforks.py | Three-ordered-pivot Andrews-style pitchfork median and parallel boundary geometry | Pivot detection, generic channel ownership or price prediction |
| domain/charts/drawing/price_levels.py | Grouped, explicitly supplied discrete price levels with ordering, identity and tick validation | Discovering market-derived levels or calculating Fibonacci formulas |
| domain/charts/drawing/rays.py | Half-infinite ray geometry from origin and direction anchors | Finite segments, infinite trendline policy or future-price inference |
| domain/charts/drawing/rectangles.py | Axis-aligned price/time rectangle and zone geometry | Supply/demand or support/resistance interpretation, screenshot detection |
| domain/charts/drawing/shapes.py | Non-specialized polygonal/composite geometry not owned by dedicated shape families | Dedicated rectangle/ellipse/arrow/channel/analytical constructions |
| domain/charts/drawing/text_objects.py | Text-box/callout bounds, anchor and optional leader geometry | Text-content validation, font metrics or OCR |
| domain/charts/drawing/trendlines.py | Two-anchor infinite/bounded line equation, explicit extension policy and trendline-specific tick-alignment/precision policy with quantization displacement; retain unrounded anchors | Trend interpretation, pivot detection or market signals |
| domain/charts/drawing/vertical_lines.py | Timestamp-aligned vertical marker geometry with explicit price extent | Event/session interpretation or time-axis extraction |
| domain/charts/geometry/coordinates.py | Immutable typed coordinate/anchor values with explicit space, axis, origin and units; PRICE preserves an unrounded estimate and is distinct from a tick-aligned drawing anchor; continuous `CHART_SLOT` remains separate from `TIME` and `BAR_INDEX` | Coordinate conversion, calibration fitting, viewport discovery, implicit tick alignment or treating elapsed timestamps and chart-slot positions as interchangeable |
| domain/charts/geometry/viewport.py | Immutable visible chart viewport bounds, price/time ranges and viewport identity/version | Screenshot boundary detection, zoom/pan commands or coordinate conversion |
| domain/charts/geometry/calibration.py | Pure calibration solution/fit from already accepted typed pixel/value correspondences; preserve source-evidence references and bind the solution to target/chart, frame, viewport identity/version, axis and coordinate-frame context | Anchor discovery/adjudication, raw Vision/OCR payloads, observation-envelope acceptance, quality thresholds, applying transforms or recalibration workflow |
| domain/charts/lifecycle/object_lifecycle.py | Pure chart-object lifecycle state vocabulary and legal transition invariants | Workflow sequencing, input, persistence or retries |
| domain/charts/lifecycle/object_update.py | Pure eligibility and invariant validation for a proposed update to an identified drawing object | Locating/selecting objects, dispatch, applying updates or post-action verification |
| domain/charts/lifecycle/object_deletion.py | Pure deletion eligibility decision from ownership, protection, identity certainty and scoped intent | Finding/clicking objects, user-confirmation workflow or claiming deletion occurred |
| domain/charts/registry/object_registry.py | In-memory domain identity/index semantics and deterministic metadata lookup for chart objects | Durable persistence, visual discovery, matching or mutation |
| contracts/analysis.py | Typed boundary schemas for findings, provenance, confidence and pairwise outcomes; each dependency reason has its own evidence/input-path record, with validation evidence kept separate and disposition invariants enforced | Analysis formulas, regime-classification policy, alignment policy or workflow orchestration |
| contracts/drawing_capabilities.py (future) | Platform-neutral per-canonical-tool, target-profile and operation capability records, evidence references, freshness and disposition vocabulary | Vendor UI labels/enums, evidence gathering/aggregation, semantic tool choice, geometry, callable Protocols or I/O |
| ports/repository_port.py | Declare narrow source-neutral persistence Protocols only; signatures use canonical aggregate/domain types and explicit outcome types owned at the appropriate data boundary | Persistence outcome schema ownership, database/ORM/filesystem implementation, business rules or universal CRUD |
| storage/observation_repository.py | Persist and retrieve structured observation envelopes and their frame/screenshot references | Raw screenshot binary storage, Vision extraction or observation acceptance |

Boundary clarifications:
- `coordinates.py` defines coordinate values, including continuous `CHART_SLOT`; an integer `BAR_INDEX` is an observation identity scoped to a particular ordered series/frame and is not interchangeable with a chart-slot coordinate or timestamp. `viewport.py` defines the visible chart domain; `calibration.py` solves mapping parameters; `calibration_quality.py` judges solution quality; `transform.py` applies an accepted transform. These are separate mathematical responsibilities.
- `object_lifecycle.py` owns valid state transitions; Application workflows own sequencing; `object_update.py` and `object_deletion.py` are pure eligibility policies; adapters only dispatch approved visual operations.
- `object_registry.py` is a deterministic domain index, not durable storage. Repositories remain the persistence source of truth.
- `duplicate_detection.py` is retained as a pure helper with a distinct grouping algorithm; `matching.py` is the intended consumer. Its implementation and tests remain pending.
- `observation_repository.py` stores structured observation records and references; `screenshot_repository.py` stores the raw screenshot/frame artifacts. Do not duplicate image bytes in the observation repository.
- Drawing geometry files are justified by distinct mathematical constructions, not by the number of toolbar buttons. Shared validation/primitive logic belongs in canonical shared modules and must not be copied into every family.


## Package initializer ownership

Every `__init__.py` is a package-boundary declaration, not a service or composition root. Initializers must remain side-effect-free, must not start I/O/background work, and must not import concrete outward adapters. Public re-exports are allowed only for deliberately stable APIs and must not create dependency cycles or eager optional-dependency loading.

| File | Exclusive responsibility | Must not own |
|---|---|---|
| __init__.py | Root package identity and minimal stable package metadata | Runtime startup, adapter wiring, I/O or broad re-exports |
| adapters/__init__.py | Adapter namespace boundary | Concrete adapter initialization or platform access |
| adapters/broker/__init__.py | Namespace for any separately approved broker-metadata adapters | Broker connection/login, account access or hidden terminal data channels |
| adapters/desktop/__init__.py | Desktop adapter namespace boundary | Window enumeration, capture or input at import time |
| adapters/metatrader/__init__.py | MetaTrader-specific visual-adapter namespace | MT5 SDK/API, MQL5 bridge, terminal IPC or trading initialization |
| adapters/vision/__init__.py | Vision adapter namespace and side-effect-free import boundary | Capture, OCR/model startup, window access or input dispatch |
| application/__init__.py | Application workflow namespace and stable entry points only | Workflow execution, adapter wiring, I/O or domain rules |
| contracts/__init__.py | Platform-neutral boundary-contract namespace | Runtime validation service, adapter imports or duplicated schemas |
| domain/__init__.py | Pure Domain namespace boundary | Application orchestration, I/O or concrete dependencies |
| domain/analysis/__init__.py | Market-analysis Domain namespace | Analysis execution orchestration or duplicated formulas |
| domain/charts/__init__.py | Chart Domain namespace | Vision, UI, MT5 or persistence behavior |
| domain/charts/drawing/__init__.py | Drawing specification/geometry package boundary | Tool execution, toolbar discovery or market interpretation |
| domain/charts/geometry/__init__.py | Pure geometry, calibration and transform package boundary | Pixel acquisition, UI actions or adapter imports |
| domain/charts/lifecycle/__init__.py | Pure chart-object lifecycle policy package boundary | Workflow sequencing, input, persistence or recovery execution |
| domain/charts/model/__init__.py | Stable immutable chart-model exports only | Duplicate model invariants, mutable global registries or workflows |
| domain/charts/registry/__init__.py | Domain object-registry namespace | Global mutable registry or durable persistence |
| domain/charts/verification/__init__.py | Pure chart-verification policy namespace | Screenshot acquisition, workflow orchestration or UI dispatch |
| domain/instruments/__init__.py | Instrument model and constraint namespace | Broker acquisition or order execution |
| domain/market_data/__init__.py | Normalized market-data value/policy namespace | Market-data acquisition or storage initialization |
| domain/market_state/__init__.py | Market-state model namespace | Data acquisition, analysis orchestration or trading decisions |
| intelligence/__init__.py | Analysis-intelligence coordination namespace | Model loading, network access, autonomous order execution or global startup |
| interaction/__init__.py | Platform-neutral visual interaction policy/orchestration namespace | Input ownership acquisition, desktop access or key/pointer actions |
| observability/__init__.py | Audit/event/failure/metrics namespace | Global logging handlers, exporters, file/network I/O or sensitive data collection |
| ports/__init__.py | Application-facing capability Protocol namespace | Concrete adapter implementations or runtime connections |
| safety/__init__.py | Pure safety and manual-only policy namespace | UI dispatch, broker access or order execution |
| storage/__init__.py | Persistence adapter/repository namespace | Opening databases/files or initializing connections at import |

Boundary clarifications:
- Empty initializers are not evidence of missing business functionality. Their package-boundary responsibility is satisfied by remaining minimal and side-effect-free; do not add convenience exports without a demonstrated stable public API.
- Initializer imports must be tested for side effects and dependency direction once executable modules exist.
- The package initializer does not inherit the responsibilities of every module in its directory; it only defines the namespace/public import boundary.


## Responsibility queue status

**Status: Resolved.** The 14-file queue has been fully adjudicated in [ADR-0003](../adr/ADR-0003-resolve-broker-and-observation-responsibilities.md): six empty, out-of-scope or duplicative modules were removed; eight modules were retained with exclusive responsibilities. No unresolved file remains in this queue. This is responsibility allocation, not implementation evidence.

The approved additions `contracts/process.py`, `ports/process_port.py`, `adapters/desktop/process_controller.py`, `contracts/terminal.py`, `ports/visual_observation_port.py` and `contracts/drawing_capabilities.py` remain separate from the current source inventory and must not be created as empty placeholders. The visual-frame and Vision-observation Contracts are now present on this feature branch.


## Follow-up architecture adjudication (2026-12-26)

This section records the source-level follow-up audit against the current feature-branch tree. It resolves ownership and implementation gates; it does not claim that docstring-only or empty modules are executable.

### Contract and Port ownership

| Existing file | Decision | Required boundary / implementation gate |
|---|---|---|
| contracts/instruments.py | Retain as the canonical neutral data-schema boundary for instrument specifications, broker constraints, source identity/provenance and explicit unknown/unavailable states. | Domain instrument models retain intrinsic invariants; this Contract owns only data exchanged across the approved metadata boundary. Implement typed schemas only when the exact fields and adapter/Application consumer are approved. |
| ports/broker_metadata_port.py | Retain; callable Protocols only. | It may consume/return canonical contracts/instruments.py data. Its current source Docstring incorrectly says the Port owns neutral metadata contracts; align that Docstring when source documentation edits are authorized. Do not duplicate instrument schemas here. |
| contracts/market_data.py | Retain as the canonical neutral market-observation data-schema boundary. | Domain market_data models own canonical value/temporal invariants. Contract schemas represent boundary data, provenance, units and explicit result states; they do not authorize a source or hidden MetaTrader data path. |
| ports/market_data_port.py | Retain; callable read-only Application Protocols only, conditional on a separately approved source. | It may consume/return contracts/market_data.py types. Its current source Docstring incorrectly claims request/response schema ownership; align it when source documentation edits are authorized. Port existence does not approve an adapter or source. |
| contracts/safety.py | Retain, but implementation is gated and not yet approved. | The current file is Docstring-only and no concrete cross-layer consumer or safety Port has been demonstrated. Implement data schemas only after an actual Application/adapter boundary is identified. If safety values remain within one layer, use the canonical Domain values and do not create a redundant Contract. No callable Protocol or safety algorithm belongs here. |
| ports/repository_port.py | Retain; narrow callable repository Protocols only. | Its current source Docstring incorrectly assigns typed save/load/query outcome ownership to the Port. Protocol signatures must use canonical aggregate/domain values and already-approved outcome types. Do not add a generic CRUD Contract, a universal repository result model, or one Port per storage filename without a demonstrated shared schema and independent consumer. |
| ports/terminal_port.py | Retain; callable terminal-session/capability Protocols only. | It must consume/return future contracts/terminal.py data. Its current source Docstring incorrectly describes terminal/session data contracts as Port-owned. |
| ports/desktop_port.py | Retain; callable desktop target/window observation Protocols only. | Request/result schemas must use existing neutral identifiers/types or a separately justified shared Contract. Its current source Docstring must not be read as permission for the Port to own data schemas. Do not create a generic desktop Contract merely to mirror each method. |
| ports/input_port.py | Retain; boundary already follows the intended split. | Callable dispatch Protocols belong here; command and receipt data belong to contracts/interaction.py. Do not redeclare either side. |

The five pre-existing Port Docstring drift items remain `broker_metadata_port.py`, `market_data_port.py`, `terminal_port.py`, `desktop_port.py` and `repository_port.py`; they are not changed by this chart-boundary alignment. The eight chart-boundary source Docstrings (`market_regime.py`, `market_snapshot.py`, drawing `planning.py`, `analytical_tool_adapter.py`, `tool_selector.py`, geometry `coordinates.py`, drawing `specifications.py` and `drawing_interactor.py`) were aligned to the exclusive ownership decisions in this register. These edits change documentation strings only: no executable definition, import, dependency, runtime behavior or test was added or changed. The source files remain non-executable placeholders where previously identified.

### Repository and storage determination

The current tree contains nine distinct storage modules: analysis, drawing, evidence, market-data, market-session, observation, scenario, screenshot and session repositories. They remain separate because their record lifecycles, sensitivity, provenance and retention responsibilities differ. Empty modules are not evidence that these responsibilities are duplicates.

- ports/repository_port.py is the abstraction boundary; storage/*_repository.py modules are concrete persistence owners when implemented. No storage module may own Domain invariants or Application workflow decisions.
- observation_repository.py stores structured observation records and links to frame artifacts; screenshot_repository.py stores the bounded binary frame/screenshot artifacts. Do not merge the two payload lifecycles.
- evidence_repository.py stores evidence manifests/references; analysis_repository.py stores analysis findings/reports; drawing_repository.py stores drawing records; scenario_repository.py stores composed scenarios; market_data_repository.py and market_session_repository.py store approved normalized records/calendar definitions; session_repository.py stores application/terminal session snapshots. These scopes remain distinct.
- Current repository source files are empty or Docstring-only; no concrete persistence implementation, repository Protocol method set, transaction behavior or test coverage is claimed. Before implementation, trace each repository to its actual Application consumer and specify only the operations that consumer requires.
- Do not add a generic repository base class, generic CRUD surface, or duplicate repository Port for each storage module. Add a new data Contract only when a concrete schema crosses a real boundary and has an independent consumer.

### Safety and instrument determination

- The six safety responsibilities already listed above remain separate: entry/exit validation, stop-loss validation, take-profit validation, risk/reward calculation, scenario structural validation and aggregate risk-validation composition. Preserve them; do not merge them into one broad validator. risk_validation.py composes results and must not duplicate the formulas of the specialist modules.
- action_guard.py owns human authorization and consequential-action preconditions; interaction/interaction_policy.py owns technical input allowlisting/bounds; manual_trading_policy.py enforces the manual-only invariant. These are three different controls. No automated order submission, modification or closure capability may be added.
- The safety source modules remain empty or Docstring-only in the audited tree. The register assigns responsibility but does not claim implemented validation or security enforcement. Implementation requires explicit typed inputs/results, deterministic validation rules, fail-closed unknown handling and tests for forbidden trading actions.
- contracts/instruments.py is retained as the shared boundary schema; domain/instruments/symbol_specification.py owns intrinsic instrument facts; broker_constraints.py owns source-labelled broker restrictions; instrument_constraints.py owns only cross-model compatibility; instrument_catalog.py owns validated catalogue lookup; trading_session.py owns instrument-specific schedule data. Do not move Domain invariants into the Contract or duplicate them in adapters.
- contracts/safety.py is not a second safety policy module. It remains a conditional data boundary only; no implementation should be added until a concrete cross-layer consumer demonstrates the need.

### Test and module-name alignment

| Existing test path | Determination | Required target |
|---|---|---|
| tests/unit/test_tool_registry.py | Empty test file; no production tool_registry.py exists. Do not create that production module. | Its intended catalog behavior belongs to domain/charts/drawing/drawing_tool_catalog.py. When tests are implemented, rename/retarget the test to the canonical drawing-tool catalog. Test object_registry.py separately only for stable chart-object identity/index behavior. |
| tests/component/test_visual_recovery.py | Empty test file; no production visual_recovery.py exists. Do not create a second recovery module. | Exercise application/recovery_workflow.py together with the existing Domain matching/reconciliation decisions and injected observation/input/persistence boundaries. Keep workflow orchestration in the Application owner. |
| tests/component/test_drawing_verification.py | Path resolves to the existing Domain owner. | Target domain/charts/lifecycle/drawing_verification.py; keep semantic/geometric verification pure and distinct from Application verification lifecycle. |
| tests/contract/test_market_data_contracts.py | Present; 8 executable contract-shape tests. | Verify immutable market observation/source/series references, timestamp clock/timezone provenance, explicit incomplete/unavailable states and schema-only boundaries; no data-source behavior is asserted. |
| tests/unit/test_instrument_constraints.py | Docstring-only test scope, not executable tests. | Test cross-model compatibility in domain/instruments/instrument_constraints.py; field-level tests remain with the canonical instrument models. |

### Visual observation boundary determination

- application/market_observation.py is the Application coordinator for one provenance-bearing visual observation envelope. It is not a capture adapter and must not own detector schemas.
- adapters/desktop/screen_capture.py owns Windows capture mechanics. ports/desktop_port.py owns desktop target/window/focus/geometry observation only. The approved future ports/visual_observation_port.py remains the single shared capture Protocol for supported platforms.
- contracts/visual_frame.py owns shared frame metadata plus immutable `bytes` payload semantics; contracts/vision_observations.py owns typed Vision result schemas; contracts/drawing_capabilities.py owns neutral per-operation capability records. The remaining future files and shared Port must not be materialized as empty placeholders.
- The audited tree has no executable end-to-end capture-to-observation pipeline or measured target-profile resource limits. The architectural payload decision is immutable `bytes` in the existing `visual_frame.py` Contract; resolve concrete pixel formats, copy count, cancellation and per-profile memory/latency ceilings before implementation. Do not create a second capture Protocol or a detector-specific Contract per Vision module.

### Evidence and status limits

The audit resolved ownership from the current feature-branch source tree and existing responsibility register. It did not implement source code, tests, persistence, adapters or platform capabilities. No test, Mypy, Ruff, coverage, security-test or CI pass is claimed. Empty/Docstring-only files remain planned responsibility declarations, not functioning features.


## Visual observation and source-authority follow-up

This determination is based on the exact feature-branch tree at the time of this audit. The listed source files are empty or Docstring-only where stated; no executable capability is implied.

### Visual capture-to-observation lifecycle

| File | Final responsibility | Current evidence and gate |
|---|---|---|
| ports/desktop_port.py | Desktop-only callable Protocols for target discovery, window identity, focus and geometry. | Source is Docstring-only. It must not own shared frame capture, frame schemas, mouse/keyboard dispatch or process launch. Request/result data must use neutral identifiers/existing types; a new Contract requires a concrete shared schema and independent consumer. |
| adapters/desktop/screen_capture.py | Concrete Windows Desktop capture mechanics for a target already selected and authorized through the desktop/capture boundaries. | Source is Docstring-only. It is not a shared Port, chart-observation workflow or quality policy. It must preserve capture errors, target/frame identity and bounded resource use when implemented. |
| ports/visual_observation_port.py | The single shared callable frame-acquisition Protocol for platform-supported visual capture. | Approved future file, not present. It must consume/return canonical contracts/visual_frame.py data and must not duplicate desktop target/focus operations or embed OS/image-library types. |
| contracts/visual_frame.py | Shared frame metadata and immutable `bytes` pixel snapshot: identity, target association, capture instant/timebase, dimensions, pixel/color format, row stride, coordinate space, crop/orientation and payload lifetime. | Implemented on the feature branch as a frozen schema with exact payload/stride validation, explicit clocks, format/origin/rotation, crop bounds and descriptive image-to-screen mapping. No resource ceiling, capture cancellation, adapter behavior or platform support is claimed. |
| adapters/vision/screenshot_quality.py | Vision-side image-quality evidence such as blur, contrast, clipping, occlusion and completeness. | Source is Docstring-only. It reports quality facts only; Application market_observation applies acceptance policy. It does not capture or persist images and does not declare chart readiness. |
| application/market_observation.py | Coordinate one visual frame request, Vision extraction and acceptance/rejection of one provenance-bearing observation envelope. | Source is Docstring-only and references future frame/observation contracts and visual/Vision Ports. It is a target workflow definition, not an executable pipeline. It must not acquire hidden market data, capture directly or own chart-state history. |
| contracts/vision_observations.py | Canonical typed schemas for chart/region/layout/viewport, raw text/axis-label, candle, drawing-object, toolbar and image-quality candidates, with frame/candidate identity, pixel geometry, detector score semantics, uncertainty and result status. | Implemented on the feature branch as frozen typed records with 23 contract tests. No detector algorithms, parsed market truth, chart-readiness decision, callable Protocol, cross-frame aggregation or empirical detector accuracy is claimed. |
| storage/observation_repository.py | Persist structured accepted/rejected observation records, provenance, status and references to frame artifacts. | Source is Docstring-only. It must not persist raw image bytes or decide whether the observation is correct. |
| storage/screenshot_repository.py | Persist/retrieve bounded binary screenshot/frame artifacts with access, retention, integrity and lifecycle metadata. | File is empty. Retain it; no binary persistence behavior is implemented or verified. Define size limits, content integrity, atomicity, access control, retention/deletion and failure/partial-write outcomes before implementation. |
| application/evidence_workflow.py | Coordinate required evidence and correlate operation/observation/artifact identifiers; validate manifest completeness and redaction before persistence. | Source is Docstring-only. Correlation here is identifier/reference association only—not analytical dependence, statistical correlation or confluence eligibility. It does not capture images, implement storage or decide semantic observation/action success. |

The lifecycle is intentionally split: desktop target/focus/geometry observation -> shared visual-frame acquisition Port -> frame quality and typed Vision extraction -> Application acceptance of one observation envelope -> structured observation/evidence persistence plus separate screenshot artifact persistence. A successful screen-capture call is not proof of a valid chart observation; a valid observation is not proof of chart readiness; persisted metadata is not proof that its referenced binary artifact is intact. Each transition requires explicit result states and provenance.

No duplicate capture Port is approved. `desktop_port.py` remains desktop target/window capability only; `visual_observation_port.py` is the shared frame acquisition boundary. Do not move capture into `market_observation.py`, `screenshot_quality.py`, or `evidence_workflow.py`.

### Market-data source restriction

The project’s MT5 observation boundary is visual-only. Accordingly:

- `application/market_observation.py` obtains facts from a captured, provenance-bearing visual frame and typed Vision observations. It must not call `ports/market_data_port.py` to fill missing, unreadable, clipped or uncertain screen values.
- `ports/market_data_port.py` and `contracts/market_data.py` may remain as a conditional, separately governed boundary for an independently approved read-only data source, but they are not an approved source for MT5 terminal observations and must not be wired into the visual observation pipeline.
- No broker API, MetaTrader Python API, MQL5 bridge, terminal memory/IPC, undocumented terminal protocol or account/trading interface is permitted as an implementation of that Port. No adapter/source is approved by this register.
- Until a distinct source, licensing/permission basis, provenance semantics, freshness model, security review and explicit project approval exist, the market-data Port capability is unavailable. The absence of that source must remain explicit; visual uncertainty must never be silently replaced with non-visual data.
- `contracts/market_data.py` remains a schema boundary, not evidence that market data is acquired, and not permission to introduce an alternate data channel. Its schemas must preserve source type and provenance so visual-derived facts cannot be confused with independently sourced facts.

### Additional source Docstring ownership drift

The following source Docstrings are not yet aligned with the canonical Contract/Port split:

- `ports/broker_metadata_port.py`: currently claims ownership of neutral instrument metadata contracts. Canonical schema owner is `contracts/instruments.py`; Port owns callable Protocols only.
- `ports/market_data_port.py`: currently claims request/response schema ownership. Canonical schema owner is `contracts/market_data.py`; Port owns callable Protocols only.
- `ports/terminal_port.py`: currently claims terminal identity/session/readiness/capability contract ownership. The future canonical data owner is `contracts/terminal.py`; Port owns callable Protocols only.
- `ports/desktop_port.py`: currently claims request/result boundaries in addition to Protocols. Keep its callable surface limited to desktop target/focus/geometry; use existing neutral identifiers/types and do not invent a mirrored desktop Contract.
- `ports/repository_port.py`: currently claims typed persistence outcome ownership. Repository Protocols may use canonical aggregate/domain values and already approved result types; the Port must not define data schemas.

These are documentation defects in source Docstrings, not accepted alternate designs. They remain unedited in this register-only phase. The register is the governing ownership decision until source documentation can be changed under the project’s no-code-writing restriction.

### Implementation status and acceptance gate

At this audit point, `market_observation.py`, `screen_capture.py`, `screenshot_quality.py`, `evidence_workflow.py` and `observation_repository.py` contain Docstrings only; `screenshot_repository.py` is empty; the three shared visual Contract/Port files are absent. Therefore the visual capture-to-observation-to-persistence path is not implemented. Before calling it complete, require contract tests for frame metadata/payload lifecycle, adapter conformance tests, Vision schema tests, Application acceptance/rejection tests, storage integrity/retention tests, and an authorized real-device integration test for each claimed platform. Mocks alone cannot establish real capture behavior.

No Windows/Android parity is claimed. Desktop capture must be validated on the actual supported Windows/MetaTrader setup. Android remains unsupported until a separate capability implementation and real-device evidence exist.


## Complete test-file responsibility and inventory reconciliation

This section assigns one test responsibility to every Python file under tests/. Test filenames describe intended scope only. The architecture guard is executable static AST inspection; it does not prove runtime behavior, adapter conformance or platform support. Package initializers define namespace boundaries only. Fixture modules provide deterministic test data and must not perform live acquisition.

**Verified test inventory at commit `dd1853628318324d5909f59f24da03956abaa07b` (tree `268f18d549df564c7fca095a081a490f140c1948`):** 48 Python test files: 33 zero-byte, 14 Docstring-only and one executable static architecture-test module. The architecture module contains six unittest methods. All 14 non-empty non-architecture test files were fetched and inspected; each contains only a module Docstring. The six architecture checks inspect syntax trees and declared import boundaries; they are not product-behavior or runtime integration tests.

| Test file | Exclusive test responsibility | Current file state |
|---|---|---|
| `tests/__init__.py` | ریشهٔ فضای نام تست‌ها؛ بدون راه‌اندازی یا side effect | خالی |
| `tests/architecture/__init__.py` | مرز بستهٔ تست‌های معماری | خالی |
| `tests/architecture/test_layer_boundaries.py` | آزمون ایستای AST برای جهت وابستگی لایه‌ها، جداسازی Contract/Port، منع importهای I/O در لایه‌های خالص و نمادهای شناخته‌شدهٔ سفارش/کانال مخفی MT5 | اجرایی: ۶ آزمون unittest؛ بدون اثبات runtime |
| `tests/component/__init__.py` | مرز بستهٔ تست‌های مؤلفه‌ای | خالی |
| `tests/component/test_chart_tool_catalog.py` | اعتبارسنجی محتوای کاتالوگ ابزارهای ترسیم: شناسهٔ یکتا، مشخصات، semantics و وضعیت پشتیبانی | خالی |
| `tests/component/test_drawing_duplicates.py` | رفتار گروه‌بندی قطعی اشیای ترسیمی تکراری و مصرف گروه‌ها توسط matching؛ حفظ ابهام و منع انتخاب مخرب | Docstring-only |
| `tests/component/test_drawing_lifecycle.py` | جریان هماهنگ چرخهٔ ترسیم از درخواست مجاز تا مشاهده و تطبیق نتیجه؛ بدون تکرار الگوریتم‌های Domain | Docstring-only |
| `tests/component/test_drawing_verification.py` | صحت‌سنجی معنایی و هندسی یک شیء ترسیمی در domain/charts/lifecycle/drawing_verification.py | خالی |
| `tests/component/test_tool_lifecycle.py` | قواعد انتقال وضعیت چرخهٔ عمر شیء ترسیمی و eligibility به‌روزرسانی/حذف؛ نه lifecycle ابزار UI | خالی |
| `tests/component/test_tool_selection.py` | انتخاب قابلیت ابزار و ساخت گام‌های ناوبری نوار ابزار از کاتالوگ و شواهد کنترل‌های قابل مشاهده | خالی |
| `tests/component/test_visual_recovery.py` | هماهنگی recovery_workflow با تصمیم‌های Domain برای matching/reconciliation؛ منع retry کور | خالی |
| `tests/contract/__init__.py` | مرز بستهٔ تست‌های قرارداد | خالی |
| `tests/contract/test_adapter_contracts.py` | انطباق Adapterها با Protocolهای Port و رفتارهای unsupported/partial/uncertain | Docstring-only |
| `tests/contract/test_market_data_contracts.py` | اعتبارسنجی schemaهای contracts/market_data.py، provenance، units، وضعیت‌های نامعلوم و حفظ fold زمانی؛ بدون تأیید منبع داده | ۹ آزمون اجرایی |
| `tests/contract/test_analysis_contracts.py` | اعتبارسنجی schemaهای یافته، claim، روش، معیار، زنجیرهٔ derivation، confidence، شواهد مستقل هر reason code و سازگاری outcome زوجی؛ بدون اجرای سیاست تحلیل | ۱۵ آزمون اجرایی |
| `tests/end_to_end/__init__.py` | مرز بستهٔ آزمون‌های انتها‌به‌انتها | خالی |
| `tests/end_to_end/test_manual_chart_drawing.py` | جریان کامل ترسیم بصری دستی با مجوز انسانی و اثبات عدم ارسال/تغییر/بستن سفارش | خالی |
| `tests/end_to_end/test_observe_analyze_draw_verify.py` | جریان کامل مشاهده، تحلیل، برنامه‌ریزی، مجوز، تعامل بصری، مشاهدهٔ مجدد و تطبیق | خالی |
| `tests/end_to_end/test_observe_analyze_verify.py` | جریان مشاهده، تحلیل و صحت‌سنجی بدون اجرای ترسیم؛ حفظ provenance و وضعیت‌های ناموفق/نامعلوم | Docstring-only |
| `tests/fixtures/__init__.py` | مرز بستهٔ fixtureها؛ بدون بارگذاری یا I/O هنگام import | خالی |
| `tests/fixtures/market_data_fixtures.py` | داده‌های آزمایشی قطعی و source-labelled برای مدل‌های market data؛ بدون اتصال به منبع واقعی | خالی |
| `tests/integration/__init__.py` | مرز بستهٔ تست‌های یکپارچه‌سازی | خالی |
| `tests/integration/test_broker_context.py` | یکپارچگی نرمال‌سازی پروفایل غیرمحرمانهٔ صریح کاربر؛ رد credential/account/connectivity | Docstring-only |
| `tests/integration/test_market_watch.py` | استخراج ردیف/سلول‌های قابل مشاهدهٔ Market Watch با provenance؛ منع API/IPC مخفی | Docstring-only |
| `tests/integration/test_terminal_lifecycle.py` | راه‌اندازی محدود، مشاهدهٔ فرایند/پنجره، readiness و recovery با تفکیک وضعیت‌ها | خالی |
| `tests/integration/test_terminal_observation.py` | مشاهدهٔ فقط‌خواندنی وضعیت Session ترمینال از مرزهای مجاز و حفظ unknown/unsupported | Docstring-only |
| `tests/integration/test_terminal_recovery.py` | بازیابی ترمینال پس از خروج فرایند، تأخیر پنجره، از دست رفتن focus و وضعیت نامعلوم | خالی |
| `tests/integration/test_visual_chart_calibration.py` | یکپارچگی capture، frame provenance، استخراج محور/viewport و کالیبراسیون روی محیط واقعی مجاز | خالی |
| `tests/integration/test_visual_interaction.py` | تعامل بصری محدود با focus/target/frame freshness، مالکیت ورودی، cancellation و release | Docstring-only |
| `tests/performance/__init__.py` | مرز بستهٔ تست‌های کارایی | خالی |
| `tests/performance/test_chart_analysis_performance.py` | اندازه‌گیری زمان/حافظهٔ تحلیل نمودار با ورودی ثابت و حدود منابع مشخص؛ بدون معیارسازی ساختگی | خالی |
| `tests/property/__init__.py` | مرز بستهٔ تست‌های مبتنی بر ویژگی | خالی |
| `tests/property/test_market_data_properties.py` | خواص و invariantهای سری زمانی، OHLC، واحدها، ترتیب و دادهٔ ناقص با ورودی مولد | خالی |
| `tests/security/__init__.py` | مرز بستهٔ تست‌های امنیتی | خالی |
| `tests/security/test_manual_trading_boundary.py` | اثبات کنترل‌های مکمل manual-only، action authorization و input allowlist؛ منع مسیر سفارش | Docstring-only |
| `tests/security/test_no_automated_order_execution.py` | کنترل معماری/وابستگی و runtime برای نبود قابلیت ارسال، اصلاح یا بستن خودکار سفارش | خالی |
| `tests/security/test_no_mt5_api_bridge.py` | کنترل وابستگی و کد برای منع MetaTrader Python API، MQL5 bridge، terminal memory و IPC مخفی | خالی |
| `tests/unit/__init__.py` | مرز بستهٔ تست‌های واحد | خالی |
| `tests/unit/test_analysis_finding.py` | invariantهای مدل Domain یافتهٔ تحلیلی، هویت claim/method/measure، provenance، temporal scope و immutability؛ بدون سیاست confluence | ۱۶ آزمون اجرایی |
| `tests/unit/test_analysis_reconciliation.py` | قواعد قطعی توافق، واگرایی و تعارض تحلیل/تایم‌فریم با حفظ شواهد متناقض | Docstring-only |
| `tests/unit/test_broker_symbol_specification.py` | نگاشت دادهٔ ابزار مالی با واحد/دقت دقیق، provenance و وضعیت unknown/stale | Docstring-only |
| `tests/unit/test_chart_geometry.py` | قواعد هندسه، مختصات، viewport، calibration، freshness و تبدیل‌های ریاضی خالص | Docstring-only |
| `tests/unit/test_entry_exit_validation.py` | اعتبارسنجی قیمت‌های ورود/خروج، جهت، واحد و هم‌ترازی tick | خالی |
| `tests/unit/test_instrument_constraints.py` | سازگاری متقابل SymbolSpecification و BrokerConstraints؛ بدون تکرار اعتبارسنجی فیلدهای منفرد | Docstring-only |
| `tests/unit/test_market_data_freshness.py` | طبقه‌بندی مستقل freshness بر اساس timestamp/reference instant/thresholdهای ورودی؛ بدون clock/I/O | ۱۱ آزمون اجرایی؛ آزمون انتقال freshness به Confluence در `test_confluence.py` است |
| `tests/unit/test_market_data_invariants.py` | invariantهای مدل‌های market data و هویت سری/رکورد منبع، و تفکیک دادهٔ ناقص/نامعتبر از مقدار صفر | ۴ آزمون اجرایی؛ مالک آزمون موجود، بدون ایجاد فایل موازی |
| `tests/unit/test_temporal.py` | instant/interval semantics، timezone/DST، provenance ساعت منبع، نیمه‌بازبودن بازه و محاسبهٔ قطعی سن | ۲۱ آزمون اجرایی |
| `tests/unit/test_multitimeframe_alignment.py` | هم‌ترازی پنجره‌های زمانی معتبر میان timeframeها؛ مستقل از تحلیل و conflict reconciliation | خالی |
| `tests/unit/test_scenario_risk.py` | اعتبارسنجی ساختاری سناریو و محاسبات مستقل risk/reward با واحدهای دقیق؛ بدون مجوز یا اجرا | خالی |
| `tests/unit/test_support_resistance.py` | استخراج/اعتبارسنجی سطوح حمایت و مقاومت از ساختار قیمت نرمال‌شده؛ مستقل از supply/demand و liquidity | خالی |
| `tests/unit/test_tool_registry.py` | آزمون lookup قطعی، یکتایی و ثبت metadata در drawing_tool_catalog.py؛ هیچ production tool_registry.py ایجاد نشود | خالی |

### Test-file alignment decisions

- `test_tool_registry.py` tests the existing `domain/charts/drawing/drawing_tool_catalog.py`; no production `tool_registry.py` is approved. Its scope is deterministic lookup/uniqueness, distinct from catalog-content validation in `test_chart_tool_catalog.py`.
- `test_tool_lifecycle.py` targets Domain chart-object lifecycle/eligibility policies, not a second UI tool lifecycle service. Keep selection behavior in `test_tool_selection.py`.
- `test_drawing_verification.py` targets the exact existing `domain/charts/lifecycle/drawing_verification.py`; it is not a missing module.
- `test_visual_recovery.py` targets `application/recovery_workflow.py` and existing Domain recovery/reconciliation decisions; do not create `visual_recovery.py`.
- The integration tests that refer to Market Watch, terminal and visual capture remain blocked by their documented contract/adapter prerequisites. Do not write mocks that falsely claim real platform integration.
- Security tests must fail closed if the project adds an order-execution surface or a hidden MT5 data/control channel. They must not be limited to checking current imports if runtime/plugin loading could bypass the boundary.
- The current specialist-to-test mapping is incomplete. No dedicated named test files are listed for `chart_patterns.py`, `entry_exit_levels.py`, `liquidity.py`, `market_bias.py`, `market_structure.py`, `momentum.py`, `price_action.py`, `supply_demand.py`, `trend_analysis.py` or `volatility.py`; there is also no `market_regime` test. Existing shared tests may be assigned only when their scope is explicit and comprehensive. A filename or Docstring does not establish coverage.
- Drawing tests are not executable: `test_chart_tool_catalog.py`, `test_tool_selection.py` and `test_drawing_verification.py` are zero-byte; `test_tool_registry.py` is zero-byte; `test_chart_geometry.py` is Docstring-only. Each canonical tool ID must map to an explicit existing test owner or a justified shared per-tool test matrix before implementation is accepted.
- No visual-frame dataset is present in the reviewed tree. `tests/fixtures/` contains only zero-byte `__init__.py` and zero-byte `market_data_fixtures.py`; the repository tree contains no image/frame fixture assets. No labelled real-client visual corpus, train/validation/held-out split or visual detector metric is established.
- The runtime safety test owners are also unimplemented: `test_no_automated_order_execution.py` and `test_no_mt5_api_bridge.py` are zero-byte, while `test_manual_trading_boundary.py` is Docstring-only. The six AST architecture checks do not prove runtime/plugin-loading safety.

## Source-root initializer inventory exception

The product-package responsibility count of 197 covers `src/mt5_human/**/*.py`, including `src/mt5_human/__init__.py`. The repository also contains an empty `src/__init__.py` outside that package inventory. It has no demonstrated product runtime consumer and is not the package initializer described by the table above. Retain it temporarily without assigning product behavior; decide whether it is an accidental package marker only after the build/package-discovery configuration is restored and reviewed. At this audit point `pyproject.toml` is empty, so deleting or retaining it as a packaging requirement cannot yet be justified. Do not count it as a product module or claim it provides packaging configuration.



## Interaction ownership adjudication

The interaction source Docstrings were compared directly. The following ownership is final for the current architecture and supersedes any broader interpretation of the individual source Docstrings.

| File | Final exclusive responsibility | Explicit boundary |
|---|---|---|
| `interaction/interaction_policy.py` | Technical allowlist and bounded-capability policy for proposed non-trading input commands | Does not establish user consent or execute input; independently denies order-related shortcuts. |
| `safety/action_guard.py` | Per-action human authorization and consequential-action precondition checks | Does not define technical input capabilities or dispatch commands. |
| `safety/manual_trading_policy.py` | Categorical invariant that automated order submission, modification and closure are forbidden | Cannot be overridden by user authorization, toolbar capability or adapter support. |
| `interaction/coordinate_clicks.py` | Validate that a requested screen coordinate belongs to the current target/chart/frame generation and is still fresh | Returns validated coordinate/target context using existing neutral values. It must not construct a second typed mouse command, dispatch input, or perform image-local/price-time transforms. Its current Docstring's phrase “produce a bounded input command” is a known ownership drift. |
| `interaction/mouse_actions.py` | Sole compiler of semantic pointer intents (move/click/press/drag/release) into canonical `contracts/interaction.py` command values | Does not validate coordinate freshness, calculate transforms, choose drawing tools, sequence gestures or call OS APIs. |
| `interaction/keyboard_actions.py` | Compile approved allowlisted keyboard intents into canonical keyboard command values with bounded duration/release semantics | Does not grant authorization, choose unrestricted shortcuts, execute OS input or represent trading commands. |
| `interaction/chart_navigation.py` | Translate high-level pan/zoom navigation intent and viewport preconditions into an ordered navigation sequence | It composes existing pointer/key command values through the canonical command builders; it must not duplicate mouse/keyboard command compilation or execute the sequence. Its current “typed interaction commands” wording must be narrowed accordingly. |
| `interaction/action_sequence.py` | Immutable ordered representation and internal-consistency validation of already constructed canonical commands | No command compilation, authorization, dispatch, OS access or visual verification. |
| `interaction/tool_selector.py` | Resolve a canonical Domain tool ID against verified runtime capability metadata for the active platform/build/context | Catalog membership alone is not proof of runtime support; no toolbar detection or activation. |
| `interaction/toolbar_navigation.py` | Build the toolbar-activation sub-sequence for an already selected and verified tool capability, using current visual toolbar candidates | Does not choose the tool, detect pixels, dispatch input or own the complete drawing sequence. Its output is a sub-sequence/steps consumed by the drawing-sequence compiler. |
| `interaction/drawing_interactor.py` | Compile a validated Domain drawing plan plus selected capability into the complete ordered drawing interaction sequence | Does not calculate geometry, validate the plan, choose capability, detect toolbar pixels, dispatch or verify chart results. |
| `interaction/visual_controller.py` | Sole executor/coordinator of serialized visual-input transactions through injected target-observation and input Ports | Revalidates target/focus/frame immediately before dispatch, enforces deadlines/cancellation/release, and returns correlated dispatch receipts. It does not own authorization, drawing semantics or recovery decisions. |
| `interaction/action_verification.py` | Validate adapter dispatch receipts against the submitted sequence, including correlation, ordering, partial execution and held-input release state | A valid receipt is not proof of a chart change; no screenshot or semantic object verification. |
| `adapters/desktop/mouse_controller.py` | Concrete low-level platform mouse input execution and honest dispatch/release outcome reporting | No coordinate meaning, freshness policy, drawing semantics, tool selection or workflow orchestration. |
| `adapters/desktop/keyboard_controller.py` | Concrete low-level platform keyboard input execution and bounded key-release outcome reporting | No shortcut authorization, tool selection, workflow sequencing or market/terminal command surface. |
| `adapters/metatrader/analytical_tool_adapter.py` | Map canonical Domain tool identifiers to build/platform-specific, evidence-backed visible MT5 UI capability descriptors | Does not detect toolbar pixels, select/activate tools, dispatch input or claim capability from static catalog membership alone. |
| `adapters/vision/toolbar_detector.py` | Detect candidate visible toolbar controls and their frame-bound pixel evidence | No capability decision, tool choice, activation or click. |
| `domain/charts/drawing/specifications.py` | Canonical platform-neutral meaning, anchor semantics and parameters for drawing tools | No catalog registration or platform-specific capability mapping. |
| `domain/charts/drawing/drawing_tool_catalog.py` | Immutable deterministic composition, uniqueness validation and lookup of canonical Domain drawing specifications | Does not claim runtime support or perform UI selection/interaction. |
| `application/drawing_workflow.py` | End-to-end orchestration of authorization, planning, tool selection, interaction, independent observation, semantic verification and reconciliation | Does not own specialist algorithms, command compilation, OS input or persistence implementation. |
| `domain/charts/lifecycle/drawing_verification.py` | Pure per-object semantic/geometric correctness verification | Does not validate dispatch receipts, run screenshots or orchestrate workflow. |
| `domain/charts/verification/visual_verifier.py` | Pure operation-scoped chart-level before/after invariant verification | Does not replace per-object verification or Application lifecycle orchestration. |

### Required execution order and no-duplication rules

1. Application/Safety establishes explicit human authorization and workflow preconditions; the manual-only policy remains an absolute prohibition on order operations.
2. Domain supplies the validated drawing plan and canonical tool identity. The catalog defines Domain-known tools; the MetaTrader adapter supplies only evidence-backed platform capability metadata; `tool_selector.py` resolves that metadata.
3. Vision supplies toolbar-control candidates. `toolbar_navigation.py` builds only the selected tool's activation sub-sequence.
4. `coordinate_clicks.py` validates screen-coordinate provenance/freshness. `mouse_actions.py` and `keyboard_actions.py` are the only semantic-to-command compilers. `drawing_interactor.py` assembles the complete drawing sequence; `action_sequence.py` represents and validates its structure.
5. `visual_controller.py` is the only sequence executor. Desktop adapters perform low-level OS input. No other Interaction module may dispatch directly.
6. `action_verification.py` checks dispatch receipts only. A fresh visual observation then feeds Domain per-object/chart-level verification; Application owns the lifecycle, reconciliation and recovery decision.

### Known source-Docstring drift to correct when source documentation edits are authorized

- `interaction/coordinate_clicks.py` currently says it produces a typed click command; this conflicts with `interaction/mouse_actions.py`, which also claims click-command compilation. Canonical command compilation is assigned solely to `mouse_actions.py`.
- `interaction/chart_navigation.py` currently says it translates navigation intent into typed commands. Narrow this to sequence composition using canonical command builders; no second pointer/key compiler.
- `interaction/toolbar_navigation.py` may build only a toolbar-activation sub-sequence; `drawing_interactor.py` owns assembly of the complete drawing sequence.
- These are documentation-boundary corrections only. No source file, runtime behavior, dependency or test was changed in this audit step.



## Domain chart-object lifecycle adjudication

The Domain lifecycle source Docstrings were compared directly. Their responsibilities are distinct when the following input/output boundaries are preserved; none is a workflow, UI adapter or persistence implementation.

| File | Final exclusive responsibility | Consumes / produces | Must not cross into |
|---|---|---|---|
| `adapters/vision/object_detector.py` | Detect non-candle drawing-object pixel candidates from an already acquired frame | Image/frame evidence -> pixel-space candidate observations with confidence/provenance | Domain identity, ownership, matching or mutation |
| `domain/charts/lifecycle/object_detection.py` | Validate and normalize structured candidates already emitted by Vision | Typed candidate descriptors -> valid/incomplete/inconsistent/unsupported normalized descriptors | Pixel processing, OCR or screenshot capture |
| `domain/charts/lifecycle/duplicate_detection.py` | Group duplicates/near-duplicates within one normalized observed-candidate set using explicit semantic/geometric criteria | Normalized candidate set + explicit tolerances -> deterministic duplicate groups and ambiguity | Intended-to-observed matching, ownership, destructive winner selection or persistence |
| `domain/charts/lifecycle/matching.py` | Match an intended drawing specification against normalized observed candidates, optionally consuming duplicate groups | Intended specification + normalized candidates + tolerances -> matched/missing/mismatched/duplicate/ambiguous classification | Pixel detection, ownership authorization, mutation or recovery sequencing |
| `domain/charts/lifecycle/ownership.py` | Classify ownership/protection from trusted creation provenance and identity facts | Provenance/identity facts -> application-owned/user-owned/unknown and protection decision | Inferring ownership from appearance/similarity, discovery, matching or mutation |
| `domain/charts/lifecycle/object_lifecycle.py` | Define one object operation's lifecycle states and legal transitions | Current immutable state + proposed transition/evidence -> allowed transition or typed rejection | Workflow sequencing, clicking, persistence, retry or terminal control |
| `domain/charts/lifecycle/object_update.py` | Pure eligibility/invariant validation for a proposed update to an identified object | Current/proposed normalized object + geometry/ownership facts -> allow/deny/indeterminate | Locating, selecting, applying or verifying the update |
| `domain/charts/lifecycle/object_deletion.py` | Pure deletion eligibility from identity certainty, ownership, protection and scoped intent | Normalized identity + ownership/protection + deletion intent -> allow/deny/indeterminate | UI deletion, confirmation collection, retries or claiming deletion occurred |
| `domain/charts/lifecycle/object_recovery.py` | Decide whether a particular interrupted object operation is safe to resume | Original intent + lifecycle/matching/ownership/evidence facts -> safe/unsafe/indeterminate resumability | Requesting fresh observations, retry sequencing or human-review workflow |
| `domain/charts/lifecycle/reconciliation.py` | Classify intended-versus-observed object discrepancies using existing match/ownership/lifecycle facts | Intended state + match/ownership/lifecycle results -> satisfied/partial/conflict/ambiguous/unresolved classification | Re-running matching, requesting observations, retrying or mutating objects |
| `domain/charts/lifecycle/drawing_verification.py` | Verify semantic/geometric correctness of one normalized observed drawing against its intended specification | Intended spec + normalized observed object + explicit constraints -> verified/mismatched/incomplete/indeterminate | Dispatch-receipt validation, image processing, freshness/target validation or workflow orchestration |
| `domain/charts/verification/visual_verifier.py` | Verify operation-scoped chart-level invariants against before/after snapshots | Before/after accepted chart snapshots + invariant set -> operation-level verification result | Per-object geometry verification, capture, readiness history or recovery workflow |
| `application/drawing_workflow.py` | Orchestrate the complete authorized drawing lifecycle and invoke the specialist Domain/Interaction decisions | User intent, authorization, accepted observations and specialist results -> traceable operation outcome | Owning any of the algorithms above, low-level input, persistence implementation or trading actions |
| `application/recovery_workflow.py` | Orchestrate recovery after obtaining fresh observations and Domain resumability/reconciliation decisions | Interrupted operation + fresh evidence + Domain decisions -> stop/resume/review/safe-retry workflow outcome | Deciding domain matching/resumability algorithms, blind retry, terminal process mechanics or direct input dispatch |

### Lifecycle invariants and adjudication

- Vision `object_detector.py` identifies pixel candidates; Domain `object_detection.py` validates structured candidate semantics. These are separate representations and stages, not duplicate detectors.
- `duplicate_detection.py` performs within-set duplicate grouping; `matching.py` performs intended-to-observed correspondence. The grouping algorithm is distinct and remains retained, while `matching.py` is its intended consumer. No executable consumer currently exists; implementation must prove the call path and avoid creating a second general matcher.
- Ownership is never inferred from visual similarity. Matching does not imply ownership. Unknown or user-owned objects remain protected by default.
- `object_update.py` and `object_deletion.py` are separate pure eligibility decisions. Neither applies the action or substitutes for Application authorization/confirmation.
- `object_lifecycle.py` validates state transitions; `object_recovery.py` decides domain resumability; `reconciliation.py` classifies discrepancies. Application owns observation acquisition, recovery sequencing and any permitted retry after fresh reconciliation.
- `drawing_verification.py` is per-object semantic/geometric verification. `visual_verifier.py` checks operation-level chart invariants. `interaction/action_verification.py` checks dispatch receipts only. A successful result at one level cannot be promoted into success at another.
- The ten Domain lifecycle files fetched in this review contain Docstrings only; no functions, classes, import graph or runtime behavior was found in those files. Their responsibilities are architectural assignments, not implemented policies.
- Retain these files; no deletion or merge is justified by naming similarity. Any future consolidation requires evidence that a distinct algorithm/consumer is absent and that the owning responsibility can be preserved without loss.



## Geometry and visual-coordinate ownership adjudication

The geometry and Vision coordinate source Docstrings were compared directly. Their responsibilities are separated by coordinate-space boundary and by observation versus mathematical interpretation.

| File | Final exclusive responsibility | Boundary / hand-off |
|---|---|---|
| `adapters/vision/coordinate_mapper.py` | Convert image-local pixel coordinates to captured-screen pixel coordinates using crop offset, display origin and frame identity | Vision/frame metadata only; no price/time transform, calibration fit, freshness policy or input dispatch. |
| `adapters/vision/chart_viewport_detector.py` | Detect candidate pixel bounds of the drawable plot viewport inside an already detected chart pane | Emits a frame-bound visual candidate; Domain `geometry/viewport.py` owns the validated viewport model. |
| `adapters/vision/price_axis_reader.py` | Extract visible price-axis text/tick candidates and pixel positions | No scale fitting, price transform or authoritative market-data claim. |
| `adapters/vision/time_axis_reader.py` | Extract visible time-axis text/tick candidates and pixel positions | No timezone policy, candle timestamp reconstruction or time transform. |
| `adapters/vision/chart_scale_reader.py` | Compose price-axis and time-axis observations from the same frame/region into one provenance-linked scale-observation envelope | No OCR engine, tick extraction, scale mathematics, calibration or cross-frame state. |
| `adapters/vision/scale_observer.py` | Documentation-only consolidation guard recording that no second scale extraction pipeline is permitted | Retain temporarily as an explicit no-runtime-responsibility marker; do not implement. Reconsider removal only after exact in-repository and external-reference review. |
| `domain/charts/geometry/coordinates.py` | Immutable typed coordinate/anchor values with explicit space, axis, origin and units | Defines values only; no coordinate conversion or calibration fitting. |
| `domain/charts/geometry/viewport.py` | Validated immutable chart viewport model, visible price/time ranges and identity/version | Consumes validated measurements; no screenshot detection or pan/zoom input. |
| `domain/charts/geometry/scale.py` | Mathematical price/time scale semantics, modes, ranges and units | No OCR, calibration fitting or coordinate application. |
| `domain/charts/geometry/calibration.py` | Solve/represent a calibration from already validated anchor correspondences | No anchor discovery, quality acceptance or transform application. |
| `domain/charts/geometry/calibration_quality.py` | Apply explicit residual/coverage/confidence thresholds to an existing calibration solution | No calibration solving, silent threshold relaxation or recalibration workflow. |
| `domain/charts/geometry/transform.py` | Apply forward/inverse conversions between typed coordinate spaces using accepted calibration, scale and viewport | No image observation, anchor discovery, calibration solving or UI action. |
| `interaction/coordinate_clicks.py` | Validate that a screen coordinate is current for the target/chart/frame generation before it can be used | Does not map image-local pixels or convert price/time; returns validated coordinate context for the canonical mouse-command compiler. |

### Coordinate transformation chain

1. Vision detectors/readers identify pixels and preserve source-frame coordinates/provenance.
2. `coordinate_mapper.py` applies only image-crop/display-origin mapping into screen-pixel coordinates.
3. Domain `coordinates.py` represents typed values; `viewport.py` and `scale.py` represent validated chart context.
4. `calibration.py` solves mapping parameters from validated anchors; `calibration_quality.py` decides whether that solution meets explicit thresholds.
5. `transform.py` applies accepted mathematical conversions between screen/chart/price/time spaces.
6. Interaction `coordinate_clicks.py` rejects stale or target-mismatched screen coordinates immediately before command construction; `visual_controller.py` rechecks freshness again at dispatch time to close the time-of-check/time-of-use gap.

No single module may collapse these stages. Image-local-to-screen mapping is not price/time calibration; calibration solving is not calibration acceptance; an accepted transform is not proof that its source frame remains current.

### Retention and implementation status

- Retain the distinct geometry files; their mathematical inputs/outputs differ and the responsibilities do not justify merging.
- Retain `scale_observer.py` for now only as a documented consolidation guard. It owns no executable behavior and must not grow a parallel OCR/scale pipeline. This is not a permanent approval of a second scale module.
- The reviewed geometry/Vision/Interaction files contain Docstrings only. No transform, calibration, detector, mapper or freshness behavior is implemented or verified by these files.



## Application workflow ownership adjudication

The Application workflow source Docstrings were compared directly. Their responsibilities are separated by scope and lifecycle level; they must coordinate through declared interfaces rather than import or repeat one another's algorithms.

| File | Final exclusive responsibility | Scope boundary |
|---|---|---|
| `application/orchestrator.py` | Top-level dispatch of an explicitly initiated application request; establishes operation context, deadline, cancellation, correlation, admission and shutdown | Selects a workflow but does not implement chart-specific workflow logic, implicit retries or adapter mechanics. |
| `application/chart_workflow.py` | Route and compose one chart-level user use case across observation, analysis and explicitly authorized drawing workflows | Does not capture, decide readiness, analyze, draw, verify, recover or dispatch input. |
| `application/market_observation.py` | Acquire and accept/reject exactly one provenance-bearing visual observation envelope | No multi-frame state history, chart readiness, detector algorithms, direct capture implementation or hidden market-data fallback. |
| `application/chart_state_workflow.py` | Compare successive accepted observation snapshots, classify state changes/invalidation and determine readiness for a requested workflow | No capture, raw-image revalidation, chart-object matching or operation-specific drawing verification. |
| `application/analysis_workflow.py` | Convert neutral finding DTOs into canonical Domain findings without loss; map Domain pairwise dependency assessments into neutral Contract outcomes without changing disposition; then coordinate analytical capabilities over accepted observations | No Contract schema ownership, image acquisition, analysis formulas, timeframe UI switching, drawing or trading. |
| `application/drawing_workflow.py` | Orchestrate one authorized drawing lifecycle: preconditions, plan, authorization, interaction, fresh observation, semantic verification and reconciliation | No geometry/matching algorithms, command compilation, low-level input, persistence implementation or order action. |
| `application/recovery_workflow.py` | Orchestrate safe recovery after interrupted visual operations using fresh observations and Domain resumability/reconciliation decisions | No Domain recovery algorithms, blind retry, terminal restart/process launch or low-level input mechanics. |
| `application/terminal_lifecycle.py` | Coordinate terminal-session startup/readiness/shutdown for a user-requested workflow using process/terminal/desktop Ports | No OS process creation, window/focus mechanics, terminal internals or chart-operation recovery. |
| `application/evidence_workflow.py` | Define/correlate required pre/post/failure evidence, validate manifest completeness and coordinate redaction before persistence | No screenshot capture, image encoding, repository implementation, audit transport or semantic success decision. |
| `intelligence/analysis_engine.py` | Top-level coordination of focused analysis over one accepted market snapshot | No acquisition, persistence, duplicate timeframe orchestration or Domain formula ownership. |
| `intelligence/timeframe_analyzer.py` | Coordinate independent analysis of eligible timeframe inputs and delegate Domain aggregation/alignment/reconciliation | No data acquisition, chart timeframe UI switching, temporal semantics or Domain conflict policy. |

### Workflow hand-off rules

- `orchestrator.py` dispatches a top-level request; `chart_workflow.py` routes a chart-level request. They must not both run the same specialist workflow or own competing retry/shutdown policies.
- `market_observation.py` validates one frame/envelope; `chart_state_workflow.py` compares accepted envelopes over time. One-frame validity is not chart readiness.
- `analysis_workflow.py` is the sole Application boundary for Contract-finding-DTO to Domain-finding conversion and coordinates a request over accepted facts; `analysis_engine.py` and `timeframe_analyzer.py` coordinate analysis capabilities; Domain modules own analytical transformations and reconciliation rules.
- `drawing_workflow.py` owns the drawing use-case lifecycle; Interaction compiles and executes visual commands; Domain owns geometry, matching, ownership and verification decisions.
- `recovery_workflow.py` owns chart-operation recovery orchestration; `terminal_lifecycle.py` owns terminal session lifecycle. A chart-operation recovery must not silently restart a terminal, and terminal readiness must not imply chart-operation success.
- `evidence_workflow.py` coordinates evidence requirements and manifest completeness; `observability/evidence_recorder.py` associates evidence references; Storage repositories persist records/artifacts. These are three separate stages and none owns ANA-03 analytical dependence classification.
- `intelligence/timeframe_analyzer.py` may coordinate repeated analysis only after a real, authorized source of timeframe inputs is provided. The current tree does not establish a complete visible-UI timeframe-switching and multi-frame capture capability; do not assume one or introduce hidden MT5 data access.

### Implementation status

All ten Application/Intelligence files listed above were fetched and found to contain Docstrings only, with no executable definitions or imports. Their workflow boundaries are architecture assignments; no workflow, lifecycle, readiness, analysis coordination or recovery behavior is currently verified by those files.



## Terminal, desktop and process-boundary adjudication

The terminal and desktop source Docstrings were compared directly. Their responsibilities are split by the resource they observe or control; terminal-specific semantics must not leak into desktop mechanics, and Application must not call platform APIs directly.

| File | Final exclusive responsibility | Must not own |
|---|---|---|
| `adapters/desktop/window_observer.py` | Concrete desktop window discovery and observation of window identity, focus and geometry | Terminal session semantics/readiness, screenshot payload capture, mouse/keyboard dispatch or process creation. |
| `ports/desktop_port.py` | Callable Protocols for desktop target/window identity, focus and geometry observation | Request/result data schemas, shared visual frame acquisition, input dispatch, process launch or platform implementation. |
| `adapters/desktop/screen_capture.py` | Concrete Windows Desktop mechanics for capturing a frame from an already identified/authorized target | Window discovery/focus policy, shared Port ownership, OCR/quality/semantic interpretation or persistence. |
| `ports/visual_observation_port.py` (future) | The single shared callable Protocol for bounded platform-supported visual-frame acquisition | Frame metadata schema, desktop window mechanics, image processing or terminal-specific policy. |
| `contracts/visual_frame.py` (future) | Platform-neutral frame identity/metadata plus immutable `bytes` pixel snapshot and explicit payload value/lifetime semantics | Capture operation, OS/native image objects or Vision algorithms. |
| `adapters/metatrader/terminal_launcher.py` | Translate validated MetaTrader-specific launch configuration into the canonical future process-start request | OS process creation, shell execution, arbitrary commands, readiness evaluation or order operations. The file is currently empty. |
| `contracts/process.py` (future) | Platform-neutral bounded process-start request/result/status/error data | Callable Protocols, process APIs or terminal readiness. |
| `ports/process_port.py` (future) | Callable bounded process-start Protocol using canonical process Contract types | Process data schemas, executable configuration, OS implementation or arbitrary shell strings. |
| `adapters/desktop/process_controller.py` (future) | Windows Desktop implementation of the process-start Port using explicit executable policy and structured arguments | MetaTrader-specific launch configuration, window/focus observation, terminal readiness or trading. |
| `adapters/metatrader/terminal_session.py` | Read-only MetaTrader-specific terminal/session observation and normalization from approved visible/session evidence | Process creation, OS window mechanics, reconnect/restart actions, final Application readiness policy or hidden MT5 APIs. |
| `contracts/terminal.py` (future) | Platform-neutral terminal identity, session observation, readiness evidence and non-trading capability data | Process-start data, callable Protocols, OS/vendor types or workflow logic. |
| `ports/terminal_port.py` | Callable Protocols for read-only terminal-session observation and explicitly enumerated non-trading capabilities; consumes/returns canonical future terminal Contract data | Terminal data schemas, process launch, window/focus mechanics, concrete implementation or trading operations. |
| `application/terminal_lifecycle.py` | Coordinate process request (when available), terminal/window observations, bounded waits, readiness, shutdown and cancellation | Concrete process/window/capture APIs, MetaTrader-specific adapter mechanics or chart-operation recovery. |

### State separation and hand-off

- Process start result, process presence, desktop window presence, window focus, terminal-session readiness and chart readiness are separate facts. No single boolean health flag may replace them.
- terminal_launcher.py only translates validated terminal configuration; process_controller.py creates the process through process_port.py; window_observer.py observes the desktop window; terminal_session.py observes terminal-specific session facts; terminal_lifecycle.py coordinates readiness.
- `screen_capture.py` acquires frame bytes/metadata for an identified target; `visual_observation_port.py` is the shared capture abstraction; `visual_frame.py` owns canonical frame metadata and immutable payload value/lifetime semantics. Capture success is not chart readiness.
- Terminal session observation is read-only. Recovery/reconnection orchestration belongs to Application and must use fresh evidence; no hidden terminal control channel is permitted.
- The current terminal_session.py Docstring describes “reconnection adapter”. This is broader than its assigned read-only observation role and must be narrowed when Source Docstring edits are authorized.
- ports/desktop_port.py, ports/terminal_port.py and ports/repository_port.py currently describe request/result or data-contract ownership in their Docstrings. Their canonical role is callable Protocols only; all data schemas remain in the appropriate Contracts/Domain owners.
- The reviewed existing terminal/desktop source files contain only Docstrings or are empty. The future Process/Terminal/Visual files are absent. No process-launch, session-readiness, window-focus or frame-capture capability is implemented or verified by these files.


## Storage and observability ownership adjudication

The Storage and Observability source files were compared directly. Their responsibilities are distinct by record meaning, payload type, sensitivity and lifecycle. They must not be collapsed into a generic repository/logger or made responsible for Application decisions.

| File | Final exclusive responsibility | Must not own |
|---|---|---|
| `observability/audit_trail.py` | Append-oriented, tamper-evident record of security-relevant and consequential activity with actor/action/target/outcome provenance | General debug events, metrics aggregation, screenshot bytes or workflow decisions. |
| `observability/event_log.py` | Structured operational lifecycle events for diagnosis and traceability | Security audit policy, metric aggregation, raw evidence storage or secret collection. |
| `observability/failure_recorder.py` | Normalize and record failure/partial/unknown outcomes with correlation and safe diagnostic context | Retrying, recovering, swallowing errors, or logging credentials/account-sensitive values. |
| `observability/evidence_recorder.py` | Record and associate identifiers/references for screenshots, observations, UI dispatch receipts and verification outcomes | Analytical evidence-dependence classification, statistical correlation, evidence requirement policy, capture mechanics, binary artifact persistence or semantic success decisions. |
| `observability/metrics.py` | Bounded low-cardinality performance/reliability measurements | Business decisions, audit records, high-cardinality personal data or evidence payloads. |
| `storage/observation_repository.py` | Persist structured accepted/rejected observation envelopes, provenance/status and references to frame artifacts | Raw screenshot bytes, Vision extraction or acceptance decisions. |
| `storage/screenshot_repository.py` | Persist/retrieve bounded binary screenshot/frame artifacts with integrity, access and retention lifecycle | Observation metadata semantics, evidence acceptance or chart interpretation. |
| `storage/evidence_repository.py` | Persist/retrieve evidence manifests and correlated references with access/redaction/retention metadata | Capture, image processing or an undifferentiated raw-image store. |
| `storage/analysis_repository.py` | Persist/retrieve analysis reports/findings and their provenance/evidence links | Analysis formulas, conflict policy or deciding whether a finding is correct. |
| `storage/drawing_repository.py` | Persist intended/observed drawing records and lifecycle/version references | Geometry, matching, ownership policy, mutation or verification decisions. |
| `storage/scenario_repository.py` | Persist/retrieve composed analytical scenarios and source-finding/version references | Scenario construction, risk validation, trade authorization or execution. |
| `storage/market_data_repository.py` | Persist/retrieve normalized market-data records only from a separately approved source, preserving source/timeframe/provenance | Data acquisition, hidden MT5 access, freshness policy or analysis. Until a source is approved, this capability remains unavailable. |
| `storage/market_session_repository.py` | Persist/retrieve approved market/instrument calendar definitions and versions | Calendar acquisition, wall-clock access or session-membership policy. |
| `storage/session_repository.py` | Persist/retrieve application/terminal session identity and lifecycle snapshots for audit/recovery context | Process/window control, live readiness decisions or a second session state machine. |
| `ports/repository_port.py` | Declare narrow callable persistence Protocols for the records actually consumed by Application use cases | Save/load/query data-schema ownership, universal CRUD, database/filesystem implementation or business rules. |

### Record and payload separation

- An observation repository stores structured observation metadata and references; a screenshot repository stores the binary frame artifact. Neither may duplicate the other's payload lifecycle.
- An evidence recorder creates/associates operation and artifact references; an evidence workflow decides which evidence is required and whether its manifest is complete/redacted; an evidence repository durably stores the manifest. This is identifier/reference correlation only. Analytical lineage-dependence and independent-contribution eligibility are exclusively owned by Domain confluence.py under ANA-03; these are not interchangeable stages.
- Audit trail records security-relevant actions; event log records operational lifecycle events; failure recorder preserves failure/unknown diagnostics; metrics records bounded aggregate measurements. Do not send sensitive screen content or credentials into ordinary logs/metrics.
- Analysis, drawing, scenario, market-data, market-session and session repositories remain separate because their domain meaning, provenance, sensitivity, consistency and retention requirements differ. Similar storage mechanics do not justify merging their aggregate boundaries.
- Repository Protocol methods must be driven by actual Application consumers. Do not create a repository per filename merely to mirror the directory, and do not invent a universal CRUD Contract.
- Persisted metadata does not prove a referenced screenshot exists or is intact. Artifact integrity, atomicity, access control, size limits, retention and deletion must be explicit in the binary repository contract.
- Storage must not silently fill missing observations or act as a market-data source. Market-data persistence is conditional on a separately approved source and cannot bypass the visual-only MT5 observation rule.
- The reviewed non-empty Observability/Storage files contain Docstrings only; the remaining listed modules are empty. No database, filesystem persistence, audit integrity, event transport, failure recording, metrics or evidence storage behavior is implemented or verified.


## Repository-level configuration and documentation ownership

This section extends the Python source/test inventory to every non-Python file present in the repository tree at the current audit checkpoint. Configuration files are not implementation modules; they supply validated values to their canonical code owners and cannot create new capabilities or weaken safety policy.

**Inventory:** 34 non-Python files were present in the tree. The table assigns one responsibility to each path and records whether the file is empty, non-empty or has a specific acceptance/status limitation.

| Repository file | Exclusive responsibility | Current state / restriction |
|---|---|---|
| `.github/workflows/ci.yml` | تعریف workflow رسمی CI برای نصب lockfile به‌صورت frozen و اجرای quality/type/test/security checks؛ فقط اجرای gateهای مصوب | خالی |
| `.gitignore` | مرز فایل‌های محلی/تولیدی/محرمانهٔ خارج از Git؛ virtualenv، cache، artifactهای screenshot/database و secretهای محلی باید با سیاست‌های مصوب پوشش داده شوند | خالی |
| `.python-version` | انتخاب نسخهٔ پیش‌فرض محلی Python برای uv/developer tooling؛ یک نسخهٔ دقیق، نه جایگزین بازهٔ سازگاری pyproject | خالی |
| `README.md` | صفحهٔ ورودی و فهرست ناوبری اسناد/استانداردها/ADRها/Backlog؛ نباید منبع موازی الزام یا ادعای اجرای قابلیت باشد | غیرخالی؛ لینک Chart اضافه شد؛ اختلاف عنوان پروژه همچنان باز است |
| `config/.gitkeep` | صرفاً marker نگهداری پوشهٔ config در Git؛ هیچ مسئولیت runtime ندارد | خالی؛ با وجود فایل‌های YAML فعلی از نظر Git زائد است، فعلاً بدون حذف نگه داشته شود |
| `config/analysis.yaml` | پروفایل‌ها و پارامترهای صریح تحلیل که به Domain منتقل می‌شوند؛ بدون تعریف مجدد فرمول/الگوریتم یا منبع داده | خالی |
| `config/application.yaml` | تنظیمات سطح Application برای workflowها، محدودیت‌های عملیاتی و انتخاب قابلیت‌های مجاز؛ بدون secret یا wiring پنهان | خالی |
| `config/broker.yaml` | پروفایل غیرمحرمانهٔ صریح broker مانند display identity/region/timezone/calendar/symbol naming؛ بدون credential، account ID، balance یا اتصال | خالی |
| `config/chart_tools.yaml` | تنظیمات انتخاب/فعال‌بودن ابزارهای Domain؛ نه مرجع دوم drawing specifications و نه اثبات قابلیت runtime در MT5 | خالی |
| `config/interaction.yaml` | پارامترهای محدودکنندهٔ ورودی بصری مانند bounds/deadlines/release؛ فقط می‌تواند سطح مجاز کد را محدودتر کند، نه allowlist را گسترش دهد | خالی |
| `config/metatrader.yaml` | هویت/مسیر اجرایی صریح ترمینال و تنظیمات UI/session مجاز؛ بدون shell string، script، credential، hidden API یا bridge | خالی |
| `config/observability.yaml` | تنظیمات logging/event/metrics/audit و redaction؛ بدون دادهٔ حساس، credential یا محتوای خام screenshot در log | خالی |
| `config/safety.yaml` | پارامترهای قابل تنظیم اعتبارسنجی/ریسک در محدودهٔ سیاست مصوب؛ manual-only، منع order API، authorization و fail-closed غیرقابل خاموش‌کردن‌اند | خالی |
| `config/storage.yaml` | تنظیمات backend/path/retention/access برای persistence؛ بدون secret و بدون تضعیف retention/audit/security policy | خالی |
| `config/vision.yaml` | پارامترهای کیفیت تصویر، OCR/detector و پروفایل مدل؛ بدون الگوریتم، دادهٔ تصویری یا تصمیم readiness در فایل تنظیمات | خالی |
| `pyproject.toml` | مرجع یگانهٔ metadata، package/build backend، بازهٔ Python، dependency groups و تنظیمات ابزارهای کیفیت/تست | خالی؛ build/package/dependency policy در این شاخه قابل اجرا/اثبات نیست |
| `uv.lock` | خروجی قفل‌شدهٔ dependency resolution متناظر با pyproject.toml؛ فقط توسط uv بازتولید شود، نه ویرایش دستی | خالی؛ dependency graph قفل‌شده وجود ندارد |
| `docs/EXECUTION_BACKLOG.md` | تنها صف عملیاتی مرتب‌شدهٔ remediationها، WIP limit، dependencyها، stage gate و exit evidence | غیرخالی؛ وضعیت عملیاتی باید با commitهای واقعی همگام بماند |
| `docs/audits/WB-001_SEMANTIC_OVERLAP_CANDIDATE_REVIEW.md` | گزارش شواهد و تصمیم‌های ممیزی هم‌پوشانی معنایی WB-001؛ سند ممیزی است نه منبع الزام یا صف کار | غیرخالی؛ WB-001 همچنان IN_PROGRESS طبق header |
| `docs/adr/ADR-0001-terminal-process-launch-boundary.md` | تصمیم معماری مرز Process Contract/Port/Adapter و قیود امن process launch | غیرخالی؛ Accepted for architecture, implementation deferred |
| `docs/adr/ADR-0002-remove-unconsumed-duplicate-placeholders.md` | ثبت تاریخی شواهد و تصمیم حذف پنج placeholder تکراری؛ تصمیم‌های بعدی را ADR-0003 تکمیل می‌کند | غیرخالی؛ تاریخی |
| `docs/adr/ADR-0003-resolve-broker-and-observation-responsibilities.md` | تصمیم معماری نهایی برای تعیین تکلیف ۱۴ فایل broker/observation؛ شش حذف و هشت نگه‌داری‌شده | غیرخالی؛ Accepted for architecture/documentation phase |
| `docs/charts/ARCHITECTURE.md` | بیان معماری هدف، لایه‌ها، جهت وابستگی، visual-only boundary و lifecycleهای نمودار/ترمینال | غیرخالی؛ target architecture، نه اثبات implementation |
| `docs/charts/FILE_RESPONSIBILITIES.md` | مرجع مالکیت یکتای فایل‌ها، ورودی/خروجی، مرزها، وضعیت و تصمیم‌های ادغام/نگه‌داری | غیرخالی؛ نسخهٔ 0.4.10 در زمان ممیزی |
| `docs/standards/ARCHITECTURE_AND_BOUNDARIES.md` | استاندارد تخصصی معماری، مرزبندی ماژول‌ها و dependency direction | غیرخالی؛ alignment review pending |
| `docs/standards/DEPENDENCY_BUILD_RELEASE_CI.md` | استاندارد مدیریت dependency، build، release، lockfile و CI | غیرخالی؛ alignment review pending |
| `docs/standards/ENGINEERING_GOVERNANCE_AND_EVIDENCE.md` | استاندارد مالکیت، approval، waiver، evidence gate و conflict resolution | غیرخالی؛ formal acceptance pending |
| `docs/standards/PERFORMANCE_AND_NUMERICAL_CORRECTNESS.md` | استاندارد performance engineering، benchmark evidence و numerical correctness | غیرخالی؛ alignment review pending |
| `docs/standards/PYTHON_CODING_STANDARD_MASTER.md` | سیاست مادر Python و اصول عمومی مهندسی؛ فقط نسخهٔ پذیرفته‌شده authority دارد | غیرخالی؛ v1.3.51 proposed/pending؛ v1.3.25 آخرین baseline پذیرفته‌شده |
| `docs/standards/QUALITY_AND_TYPING.md` | استاندارد کیفیت کد، type safety، Ruff، Mypy و quality gates | غیرخالی؛ alignment review pending |
| `docs/standards/RELIABILITY_CONCURRENCY_OBSERVABILITY.md` | استاندارد timeout، cancellation، concurrency، retries، failure states و observability | غیرخالی؛ alignment review pending |
| `docs/standards/REQUIREMENTS_TRACEABILITY.md` | تنها مرجع canonical شناسه‌های requirement، source mapping، applicability، owner، status و evidence | غیرخالی؛ ۷۰۰ active row Not assessed طبق header؛ compliance proof نیست |
| `docs/standards/SECURITY_AND_SUPPLY_CHAIN.md` | استاندارد threat model، trust boundaries، secure defaults، dependency/supply-chain controls | غیرخالی؛ alignment review pending |
| `docs/standards/TESTING_AND_VERIFICATION.md` | استاندارد test strategy، test layers، verification evidence و acceptance | غیرخالی؛ alignment review pending |

### Configuration safety and authority rules

- `pyproject.toml` is the canonical project/build/dependency/tool configuration. `uv.lock` is generated from it. Neither file may be replaced by README instructions or a separate dependency list.
- `.python-version` selects one local default interpreter; the supported Python range belongs in `pyproject.toml` and the compatibility matrix. A blank pin is not evidence of a configured interpreter.
- Configuration YAML supplies values only. It must not duplicate Domain algorithms, Contract schemas, or Application workflow logic.
- `safety.yaml` and `interaction.yaml` may only tighten code-enforced restrictions. They cannot enable order submission/modification/closure, bypass human authorization, disable fail-closed handling or introduce hidden MT5 channels.
- `broker.yaml` may contain only explicit non-secret profile metadata. Credentials, account identifiers, balances and login/session material are prohibited.
- `metatrader.yaml` may identify an explicitly approved terminal executable/path and visual UI target. Arbitrary shell commands, scripts, environment-secret injection, MT5 Python API, MQL5 bridge and undocumented IPC are prohibited.
- `chart_tools.yaml` cannot redefine canonical tool semantics from Domain or claim platform support. Runtime capability requires evidence-backed adapter support for the active build/platform.
- `storage.yaml` cannot weaken security, access, integrity or retention policy; `observability.yaml` cannot route secrets or raw sensitive screenshots into ordinary logs/metrics.
- All ten YAML files are empty in the audited tree; no runtime configuration values or configuration-loading behavior are implemented or verified.
- `pyproject.toml`, `uv.lock`, `.python-version`, `.gitignore` and `.github/workflows/ci.yml` are empty. Therefore this tree does not currently establish a usable build/dependency lock, interpreter pin, ignore policy or active CI workflow. Do not claim reproducible installation, CI execution or secret/artifact exclusion from these empty files.
- `config/.gitkeep` has no runtime responsibility and is redundant while tracked YAML files keep the directory present. Retain it in this phase; no deletion was performed.
- README indexes standards, Backlog, ADRs and the chart architecture/register. Keep it as a navigation page; do not copy normative requirements into it.
- Standards are specialist policy sources, not proof of implementation. The Master Policy header marks v1.3.51 proposed/pending, with v1.3.25 as the last accepted baseline; the Requirements Traceability Matrix reports active rows as Not assessed. Do not present these documents as evidence of compliance.


## Instrument, market-data and safety ownership adjudication

The instrument, temporal/market-data and safety source Docstrings were compared directly. Their responsibilities are separate by data authority, invariant ownership and decision stage.

| File / group | Final exclusive responsibility | Boundary / prohibition |
|---|---|---|
| `domain/instruments/symbol_specification.py` | Intrinsic instrument identity, precision, tick size/value, contract units and declared specification semantics | No broker-specific restrictions, acquisition or order execution. |
| `domain/instruments/broker_constraints.py` | Source-labelled broker-specific volume/stop/freeze/session constraints | No intrinsic tick/precision ownership, broker connectivity or order execution. |
| `domain/instruments/instrument_constraints.py` | Pure cross-model compatibility checks between SymbolSpecification and BrokerConstraints | No field-level duplication, acquisition or order validation. |
| `domain/instruments/instrument_catalog.py` | Validated catalogue, canonical lookup and selection metadata for known instruments | No UI reading, broker connection or trading eligibility decision. |
| `domain/instruments/trading_session.py` | Instrument-specific schedule definitions/exceptions from supplied validated calendar data | No calendar acquisition, clock access or generic session-membership policy. |
| `contracts/instruments.py` | Neutral boundary schemas for instrument specification, broker constraints, source/provenance and unknown/unavailable outcomes | Data only; no Domain invariants, broker SDK or acquisition. |
| `ports/broker_metadata_port.py` | Callable read-only Application Protocols for explicitly approved metadata sources | Protocols only; canonical schemas belong to contracts/instruments.py. No broker login/account/order/hidden MT5 channel. |
| `domain/market_data/temporal.py` | Timestamp/interval/timezone/order/age semantics using caller-supplied reference instant | No clock, scheduler, market calendar or freshness threshold. |
| `domain/market_data/candle.py` | One instrument/timeframe OHLCV observation and its value/provenance invariants | No acquisition, OCR, freshness or multi-timeframe interpretation. |
| `domain/market_data/data_freshness.py` | Pure stale/current/expired/unknown classification from explicit timestamps and thresholds | No clock, polling, acquisition or per-timeframe state machine. |
| `domain/market_data/quality.py` | Completeness and value-validity assessment of a supplied batch | No freshness, cross-record sequence integrity, acquisition or synthesis. |
| `domain/market_data/data_integrity.py` | Cross-record ordering, duplicate sequence/timestamp and structural-gap checks | No age/freshness thresholds or completeness policy. |
| `domain/market_data/market_session.py` | Session membership interpretation from supplied timezone-aware instants and calendar intervals | No calendar downloads, clock access, broker connection or order timing. |
| `domain/market_state/timeframe_state.py` | Accepted continuity/freshness/synchronization state of one timeframe stream | No acquisition, alignment algorithm or cross-timeframe conflict policy. |
| `domain/market_state/market_snapshot.py` | Consistent point-in-time aggregate of validated instrument/price/timeframe/analysis facts | No acquisition, recomputation or persistence. |
| `contracts/market_data.py` | Neutral boundary schemas for normalized market observations, units, timeframe, provenance and explicit result states | Schema only; it does not authorize or acquire data. |
| `ports/market_data_port.py` | Callable read-only Application Protocol for a separately approved market-data source | Protocol only; canonical schemas belong to contracts/market_data.py. Capability remains unavailable until source approval; never part of visual MT5 observation. |
| `adapters/metatrader/market_data_reader.py` | No active adapter responsibility; retained as an explicit unapproved-source restriction marker | No implementation or source binding until independent source, licensing, provenance, freshness and security approval. Never use hidden MT5 APIs/MQL5/IPC. |
| `safety/entry_exit_validation.py` | Validate proposed entry/exit values, direction, units and tick alignment | No level derivation, risk/reward or execution. |
| `safety/stop_loss.py` | Validate a supplied stop-loss against entry/invalidation semantics | No inventing stop values or authorization. |
| `safety/take_profit.py` | Validate a supplied take-profit against entry/target semantics | No inventing target values or authorization. |
| `safety/risk_reward.py` | Calculate risk distance, reward distance and ratio from validated levels and instrument tick semantics | No selecting levels, recommending risk appetite or authorizing orders. |
| `safety/scenario_validation.py` | Validate structural completeness/consistency of a composed analytical scenario | No recalculating analysis, risk/reward or execution. |
| `safety/risk_validation.py` | Compose specialist validation results into one explicit aggregate assessment | No duplicate formulas or source-level modification; current Docstring wording is broader and must be narrowed. |
| `safety/action_guard.py` | Verify explicit human authorization and preconditions for one consequential visual UI action | No technical input allowlist or dispatch. |
| `interaction/interaction_policy.py` | Independently enforce bounded allowlisted non-trading input capabilities | No human-consent decision or OS dispatch. |
| `safety/manual_trading_policy.py` | Absolute invariant forbidding automated order submission/modification/closure | Cannot be configured off or overridden by authorization/tool capability. |
| `contracts/safety.py` | Conditional neutral data schemas only if a real cross-layer safety assessment boundary is demonstrated | No safety algorithm, callable Protocol or manual-only enforcement implementation. |

### Source-authority and data-path rules

- User-supplied broker profile values remain labelled as configured, not verified. No concrete broker metadata provider is approved. Broker profile/instrument/session readers cannot establish connectivity or acquire account data.
- Visible MT5 Market Watch and symbol-specification readers may report only facts actually legible in a supplied visual frame with frame/cell provenance. They do not become authoritative quote feeds or broker metadata APIs.
- The separate market-data Port remains unavailable until an independent source is explicitly approved. It must not be used to fill missing, clipped, stale or uncertain visual values in market_observation.py.
- The domain data policies remain separate: temporal semantics != freshness classification != batch quality != cross-record integrity != market-session membership != per-timeframe stream state. Their outputs may be composed, not duplicated.
- The safety validators remain narrow; risk_validation.py composes their results. Manual-only prohibition, human authorization and technical input allowlisting are separate controls and all fail closed.
- At the historical source-authority audit baseline, reviewed instrument/market-data/safety files were empty or Docstring-only. Since then, `domain/market_data/temporal.py`, `domain/market_data/price_series.py` and `domain/analysis/finding.py` have executable pure-Domain value semantics. No concrete market-data acquisition source, source adapter or safety validator is established by those additions.

### Remaining Source-Docstring ownership drift

- `ports/broker_metadata_port.py`, `ports/market_data_port.py`, `ports/terminal_port.py`, `ports/desktop_port.py` and `ports/repository_port.py` still describe data-schema/request-result ownership inside Ports. Canonical ownership remains Contract/Domain data types; Ports declare callable Protocols only.
- `contracts/drawing_plan.py` currently uses the phrase “protocol types”; it owns data request/result schemas only, never callable Protocols.
- `contracts/safety.py` currently mentions “manual-only trading boundaries”; it may describe only neutral data schemas and cannot implement or enforce the manual-only invariant.
- `safety/risk_validation.py` currently describes validation of all individual entry/exit/stop/target/risk values; it must be narrowed to composition of specialist validation results.
- `adapters/metatrader/terminal_session.py`, `interaction/coordinate_clicks.py`, `interaction/chart_navigation.py` and `interaction/toolbar_navigation.py` have the narrower ownership corrections recorded in the adjudication sections above.
- Source Docstrings are not edited in this documentation-register-only phase. These discrepancies remain explicit documentation debt, not alternate accepted designs.

### Repository identity discrepancy

The project identity is confirmed as MetaTrader (`Mohammad8917/MetaTrader`). README.md now uses that identity. `MT5-HUMAN-FOUNDATION`, `MT5HF-*`, and Foundation WB-001 references found in inherited standards, matrix, backlog and audit records are historical provenance from a different repository; they are not MetaTrader requirement IDs, approvals, active work items or evidence. Those documents are preserved but explicitly classified as non-authoritative pending project-specific adaptation. See [Project Documentation Governance](../PROJECT_DOCUMENTATION_GOVERNANCE.md).


## Executable-source and verification proof checkpoint

**Audited source/test tree:** 3c5e88ca3c8cb7add4ec0a212f41e92126136336 (commit 83371b7ab67dd60bc83287ac1fd71eabce11188d, 2026-12-26). The complete recursive Git tree contains 282 blobs: 197 product Python files, 48 test Python files and 37 non-Python files.

| Inventory | Count | Verified state |
|---|---:|---|
| Product Python source files | 197 | 48 empty; 149 contain only a module Docstring and whitespace/comments; zero executable Python statements found in the prior complete content audit. |
| Python test files | 48 | 33 empty; 13 contain only Docstrings; one executable static architecture-test module with six unittest methods. |
| Other tracked blobs (36 non-Python files plus src/__init__.py) | 37 | 15 empty; 22 non-empty. .python-version and .github/workflows/ci.yml are now populated; pyproject.toml and uv.lock remain empty. |

### What this proves — and what it does not

- Responsibility allocation is complete for the 197 product Python paths, 48 test paths and 37 non-Python paths in this tree. This proves documented ownership, not implemented architecture.
- No executable Python source exists in the audited product tree: 149 non-empty source blobs contain only a leading module Docstring and whitespace/comments, while 48 source blobs are zero bytes. There is therefore no production import graph, runtime dependency direction, object construction, workflow, adapter behavior, persistence behavior or safety enforcement to inspect. A clean/empty import graph must not be reported as architectural compliance.
- One executable architecture-test module now exists. Its six static AST checks enforce declared import direction, pure-layer I/O restrictions, Contract/Port separation and selected forbidden MT5/order symbols. These are preventive source guards, not behavioral tests. Because the current production source tree contains no executable statements, a green result is necessarily a baseline guardrail result and does not demonstrate that a functioning implementation respects the architecture.
- The other 13 non-empty test files are scope descriptions only; they contain no test functions, classes or assertions. The remaining 33 test files are zero bytes. No unit, component, contract, integration, end-to-end, security, performance or platform-behavior test is implemented.
- GitHub Actions run 51994481478 for exact head 83371b7ab67dd60bc83287ac1fd71eabce11188d completed successfully. Its three jobs passed on CPython 3.13, 3.14 and 3.15. Each job compiled the source/test files and ran the static architecture guards. This verifies that this limited check pipeline executes on all three interpreter series; it does not establish product compatibility or runtime support.
- .python-version now pins the local development interpreter to 3.15.3. CI explicitly tests the latest available patch in each of 3.13, 3.14 and 3.15. The workflow pins actions/checkout v7.0.1 and actions/setup-python v7.1.0 to their verified commit SHAs.
- pyproject.toml and uv.lock remain zero-byte files. There is no project packaging metadata, reproducible dependency lock, build/install test, Ruff enforcement, Mypy strict check, coverage measurement or security scan. The CI job deliberately uses only the Python standard library and does not claim those missing controls.
- The source-level forbidden-symbol checks cover only statically recognizable imports and AST names/attributes. They cannot rule out dynamic imports, reflection, encoded calls, native behavior or undocumented platform mechanisms; real security review and platform evidence remain mandatory.
- The recursive tree contains 282 blobs at this checkpoint. The 197 source files, 48 test files and 37 non-Python files reconcile exactly to that count.

### Mandatory evidence gates before implementation can be called proven

1. Populate the canonical project/build/dependency configuration and lockfile, then prove a clean frozen install on the declared Python/platform matrix.
2. Implement source modules in dependency order with real typed Contracts, Domain rules, callable Ports, concrete Adapters and Application orchestration; do not treat Docstring-only files as working modules.
3. Add executable architecture tests that parse/import the actual package and fail on forbidden layer edges, import-time side effects, hidden MT5 channels and order-execution surfaces.
4. Add unit, contract, component, integration, end-to-end, property, performance and security tests only for implemented and approved capabilities; ensure tests assert observable behavior rather than merely import modules.
5. Execute Ruff, Mypy strict, tests, coverage/branch coverage, build/package checks, dependency/security scans and CI on the actual branch; preserve exact command output and commit SHA as evidence.
6. Verify real Windows/MT5 visual capture, focus, bounded input, screenshot provenance and recovery on the supported terminal build. Android remains unsupported until a distinct adapter/capability implementation and real-device evidence exist.
7. Prove the manual-only boundary with architecture and security tests: no automated order submission, modification or closure; no MetaTrader Python API, MQL5 bridge, terminal memory or undocumented IPC; human authorization cannot override these prohibitions.

Until these gates pass, the correct project status is **architecture ownership documented; executable implementation and verification not established**.


## Python package initializer ownership

Every package initializer is retained as a namespace/package-boundary file only. It must not become a second service locator, dependency-injection container, global registry, runtime bootstrap, or broad re-export surface. Package initialization must be side-effect free; imports must not start processes, capture screens, connect to terminals, read files, or initialize native/UI libraries.

| File | Exclusive responsibility | Must not own |
|---|---|---|
| `src/mt5_human/__init__.py` | Root package identity and stable package metadata only | Application startup, public service facade or eager imports. |
| `src/mt5_human/adapters/__init__.py` | Adapter namespace boundary | Adapter registration or concrete initialization. |
| `src/mt5_human/adapters/broker/__init__.py` | Broker-adapter namespace boundary | Broker connection or provider selection. |
| `src/mt5_human/adapters/desktop/__init__.py` | Desktop-adapter namespace boundary | Window discovery, input dispatch or screen capture. |
| `src/mt5_human/adapters/metatrader/__init__.py` | MetaTrader visual-adapter namespace boundary | Terminal startup, hidden API/IPC or trading operations. |
| `src/mt5_human/adapters/vision/__init__.py` | Vision-adapter namespace boundary | Eager detector/model initialization or image I/O. |
| `src/mt5_human/application/__init__.py` | Application package namespace and explicitly stable public package metadata, if needed | Workflow execution, composition root or import-time orchestration. |
| `src/mt5_human/contracts/__init__.py` | Contract namespace boundary | Schema aggregation, Domain imports or callable Protocols. |
| `src/mt5_human/domain/__init__.py` | Domain namespace boundary | Application/Adapter/Port imports or global policy registry. |
| `src/mt5_human/domain/analysis/__init__.py` | Analysis-domain namespace boundary | Analysis execution or engine construction. |
| `src/mt5_human/domain/charts/__init__.py` | Chart-domain namespace boundary | Chart lifecycle orchestration or UI access. |
| `src/mt5_human/domain/charts/drawing/__init__.py` | Drawing-domain namespace boundary | Tool selection side effects or UI catalog loading. |
| `src/mt5_human/domain/charts/geometry/__init__.py` | Geometry-domain namespace boundary | Calibration acquisition or screen coordinates I/O. |
| `src/mt5_human/domain/charts/lifecycle/__init__.py` | Chart-object lifecycle namespace boundary | Workflow execution, mutation or persistence. |
| `src/mt5_human/domain/charts/model/__init__.py` | Chart-model namespace boundary | Model construction with I/O or hidden mutable singleton state. |
| `src/mt5_human/domain/charts/registry/__init__.py` | Chart-registry namespace boundary | Global registry instantiation or registration side effects. |
| `src/mt5_human/domain/charts/verification/__init__.py` | Chart-verification namespace boundary | Verification workflow execution or image acquisition. |
| `src/mt5_human/domain/instruments/__init__.py` | Instrument-domain namespace boundary | Broker metadata acquisition or connection. |
| `src/mt5_human/domain/market_data/__init__.py` | Market-data-domain namespace boundary | Data acquisition, clock access or provider binding. |
| `src/mt5_human/domain/market_state/__init__.py` | Market-state namespace boundary | Snapshot acquisition or global state mutation. |
| `src/mt5_human/intelligence/__init__.py` | Intelligence namespace boundary | Engine startup, model loading or workflow orchestration. |
| `src/mt5_human/interaction/__init__.py` | Interaction namespace boundary | Input dispatch, OS hooks or capability escalation. |
| `src/mt5_human/observability/__init__.py` | Observability namespace boundary | Logger/metrics backend initialization or event emission. |
| `src/mt5_human/ports/__init__.py` | Port namespace boundary | Runtime adapter selection, service locator or implementation imports. |
| `src/mt5_human/safety/__init__.py` | Safety namespace boundary | Global guard initialization or configurable manual-only policy. |
| `src/mt5_human/storage/__init__.py` | Storage namespace boundary | Database/filesystem initialization or repository construction. |

| `src/__init__.py` | Source-root namespace marker only; preserve until the package/build layout is configured and verified | No public package API, import side effects, package discovery logic or application startup. |

All 26 package initializers are included in the 197 product Python source-file count. The separate `src/__init__.py` marker is outside `src/mt5_human/` and is tracked separately; it must not be confused with the product package root. Their current content is empty or Docstring-only; the assignments above do not authorize eager imports or package-level runtime behavior.


## Verification delta — 2026-12-26 (source and CI follow-up)

This section records evidence gathered after the 0.4.13 inventory checkpoint. It does not claim implementation or runtime compliance.

- The exact drawing verification module path is `domain/charts/lifecycle/drawing_verification.py`; it exists and its documented scope is pure semantic/geometric comparison of a normalized observed object against an intended drawing specification. It does not capture frames, perform OCR, dispatch input, retry, or persist.
- The production path `domain/charts/registry/drawing_tool_catalog.py` does not exist; the actual drawing catalog is `domain/charts/drawing/drawing_tool_catalog.py`, which owns canonical drawing-tool definition composition and lookup. `domain/charts/registry/tool_registry.py` is absent from the current tree (it was removed in the feature history). `tests/unit/test_tool_registry.py` is zero bytes, so it currently contains no test. Do not recreate a second registry/catalog: first determine whether the intended assertions belong to `drawing_tool_catalog.py` or `object_registry.py`, then align the test filename and scope with that existing owner.
- `tests/component/test_visual_recovery.py` is zero bytes. Its intended coverage must exercise the existing `application/recovery_workflow.py` together with domain reconciliation decisions; it must not motivate a second recovery workflow.
- `safety/entry_exit_validation.py`, `safety/scenario_validation.py`, `safety/risk_reward.py`, `safety/stop_loss.py`, and `safety/take_profit.py` are zero-byte files at this checkpoint. `safety/risk_validation.py` is Docstring-only and currently describes validating entry/exit/stop-loss/take-profit/risk-reward values, which overlaps the specialized module ownership. Its intended responsibility remains composition/aggregation of validation results, not duplicate formulas. `contracts/safety.py` is only a generic one-line Docstring and does not yet specify its canonical data schemas.
- Source Docstring ownership drift remains unresolved in 12 files: five Ports (`broker_metadata_port.py`, `market_data_port.py`, `terminal_port.py`, `desktop_port.py`, `repository_port.py`); `contracts/drawing_plan.py`; `contracts/safety.py`; `safety/risk_validation.py`; `adapters/metatrader/terminal_session.py`; and `interaction/coordinate_clicks.py`, `interaction/chart_navigation.py`, `interaction/toolbar_navigation.py`. The source files were inspected but not edited. In particular, Ports must document callable Protocol ownership only; canonical request/result/status/error data belong to Contracts. `drawing_plan.py` must say data contract types, not callable protocol types. Terminal reconnection orchestration belongs to Application, not the terminal-session observation adapter. The three Interaction modules must remain within their already assigned narrow command-construction/validation responsibilities and must not absorb execution, workflow policy, or Vision detection.
- GitHub Actions run `51929456002` for head `fc550eb92e7deaa3aa15aa4949b19450c38305c8` completed with conclusion `failure`. The workflow file `.github/workflows/ci.yml` is zero bytes at this checkpoint, and the run's jobs endpoint returned no job records. The failure cause is therefore not established from the available evidence; it must not be reported as a test/lint failure or as a passing CI run. The commit status endpoint has no reported statuses. No local tests, Ruff, Mypy, build, coverage, or security scan were executed during this audit.
- These findings do not alter the existing file-retention decisions. Empty files remain assigned but unimplemented; no file is removed or repurposed by this audit.

**Checkpoint:** feature branch `feature/chart-architecture-foundation`, source tree commit `fc550eb92e7deaa3aa15aa4949b19450c38305c8`. Source code and test files remain unchanged. Runtime behavior, dependency direction, manual-only enforcement, visual-only source restrictions, and platform support remain unproven until executable implementation and independent tests/evidence exist.


### Follow-up after register 0.4.14

- The actual drawing catalog is confirmed at `domain/charts/drawing/drawing_tool_catalog.py`; it composes and provides lookup for canonical domain drawing specifications. It is not a chart-object identity registry. `domain/charts/registry/object_registry.py` remains the distinct stable object-identity/metadata index. The empty `test_tool_registry.py` must be mapped to one of these existing owners before any test rename or implementation decision; do not restore the removed `domain/charts/registry/tool_registry.py` as a duplicate.
- GitHub Actions run `51930419244` for commit `dcf3a2504d3b91803fe5ea0b5db5463e41bd1fd0` also completed with conclusion `failure`; its jobs endpoint explicitly returned `total_count: 0` and an empty jobs array. The workflow file remains zero bytes. This still does not establish a test, lint, build, or code failure reason; CI is not passing and is not usable as verification evidence at this checkpoint.

## Boundary adjudication — exclusive decision ownership (2026-12-26)

This section is the binding file-level resolution of the cross-gap ownership questions. It narrows existing owners; it does not claim implementation, executable tests or platform verification. The Gap Register may describe missing semantics and evidence, but it may not assign a competing owner.

| Decision / transformation | Sole decision or semantic owner | Sole implementation owner / boundary | Explicitly excluded owners |
|---|---|---|---|
| Specialist analysis method and eligibility/order | Each existing specialist owns its own method; GAP-ANA-06 owns required coverage, eligibility and orchestration rules | Existing `domain/analysis/*` specialists; `intelligence/analysis_engine.py` coordinates execution | `market_regime.py`, `market_snapshot.py`, drawing planner and GUI selector do not recalculate specialist methods |
| Final market-regime classification | `domain/market_state/market_regime.py` | The same Domain module implements the pure classifier from validated specialist findings | Specialists do not emit competing final regime labels; `market_snapshot.py` does not classify; `analysis_engine.py` does not decide the regime |
| Point-in-time market snapshot | `domain/market_state/market_snapshot.py` | The same Domain module assembles already validated findings and the already classified regime with shared time/provenance | No acquisition, specialist recomputation, regime classification, persistence or workflow sequencing |
| Semantic choice of drawing tool | `domain/charts/drawing/planning.py` under GAP-DRAW-04 | The same Domain module maps eligible finding/intent plus validated context to one canonical tool ID and side-effect-free plan | `constraints.py` validates intent/plan invariants only; `specifications.py` defines tool semantics; catalog composes IDs; Interaction does not make market-semantic choices |
| Runtime capability evidence and disposition | Platform-specific capability disposition belongs to the MetaTrader adapter boundary | `adapters/metatrader/analytical_tool_adapter.py` maps canonical IDs and assembles per-profile/per-operation evidence into `contracts/drawing_capabilities.py` records | Vision and Interaction produce source evidence only; `drawing_tool_catalog.py` does not claim support; `tool_selector.py` does not create or upgrade evidence |
| Runtime tool resolution | `interaction/tool_selector.py` | The same selector matches the already selected canonical ID to a current operation-specific SUPPORTED descriptor | No regime analysis, finding interpretation, toolbar detection, activation, geometry or dispatch |
| Tool geometry and static properties | Existing family owner under `domain/charts/drawing/*`; canonical schemas in `specifications.py` | Each family module implements only its own geometry; shared catalogue composes definitions | No UI click/key order, modifier key handling, build support, object ownership or lifecycle permission |
| Visual UI interaction sequence | `toolbar_navigation.py` builds toolbar-activation sub-sequence; `drawing_interactor.py` assembles complete drawing sequence; `action_sequence.py` represents it | `visual_controller.py` alone executes serialized sequences; platform adapters perform OS input | No geometry formula, market suitability, capability truth, object matching or semantic verification |
| Object identity, matching and lifecycle | Existing Domain lifecycle owners retain their listed single responsibilities | Existing `domain/charts/lifecycle/*` owners | DRAW-02 does not own identity or destructive permission; DRAW-03 does not own object identity; DRAW-01 only reports platform operation capability |
| Per-object drawing correctness | `domain/charts/lifecycle/drawing_verification.py` | The same pure Domain verifier checks semantic/geometric properties against accepted observations | `action_verification.py` checks dispatch receipts only; `visual_verifier.py` checks operation-level chart invariants; Application orchestrates but does not duplicate predicates |
| Frame payload value/lifetime | `contracts/visual_frame.py` | Capture adapter creates one immutable `bytes` snapshot and publishes it through the shared visual-observation Port | Port does not define schema; Vision does not own capture buffers; no second payload Contract/Port or native/library object crosses the boundary |
| Coordinate-space values | `domain/charts/geometry/coordinates.py` | The same Domain module defines typed coordinate values including continuous `CHART_SLOT`; transforms remain in `transform.py` | Vision mapper only maps image-local pixels to screen pixels; no module treats slot, bar identity and timestamp as interchangeable |

### Cross-gap boundaries and closure ownership

1. **ANA-05 / ANA-06 / DRAW-04:** ANA-05 owns only final regime classification. ANA-06 owns analysis coverage, specialist eligibility/order and analysis coordination. DRAW-04 owns only semantic drawing-tool eligibility/mapping from an accepted finding to a canonical drawing tool. No gap may select both analysis methods and drawing tools.
2. **DRAW-01 / DRAW-02 / DRAW-03 / LIFE-01:** DRAW-01 owns build-specific operation capability evidence; DRAW-02 owns tool geometry and static drawing properties; DRAW-03 owns UI action sequencing and interaction outcomes; LIFE-01 owns object identity, matching, ownership, lifecycle and semantic/geometric verification tolerances. The same fact may be referenced by several gaps, but only its listed owner may decide or implement it.
3. **VIS-01:** one `visual_frame.py` Contract carries metadata and immutable `bytes`; no parallel payload Contract, lease protocol or second capture Port is approved. Per-profile resource limits remain an evidence gate, not a second schema owner.
4. **GEO-01:** `CHART_SLOT` is a continuous horizontal geometric coordinate. `BAR_INDEX` is a discrete observation identity scoped to a particular ordered series/frame. `TIME` is a timestamp/temporal value. These types are not interchangeable and require explicit conversion evidence.
5. **Evidence aggregation and lineage:** raw observations/receipts remain owned by their producing Vision/Interaction components. The MetaTrader capability adapter alone converts capability evidence into per-build/per-operation dispositions. Application evidence workflow/recorder correlate operation and artifact identifiers and validate manifest completeness only. Domain confluence.py alone applies ANA-03 analytical lineage-dependence and independent-contribution eligibility; it cannot change capability truth or replace conflict/reconciliation owners.

### Boundary proof criteria

A boundary is document-proven only when (a) the responsibility table names one owner, (b) its `Must not own` field excludes adjacent decisions, (c) the cross-gap mapping identifies the one-way hand-off and canonical Contract, and (d) no second row or gap assigns the same decision/formula to another owner. Implementation proof additionally requires executable tests that reject forbidden imports/calls and prove the hand-off. Real-platform proof requires reproducible evidence for the exact target build. At this checkpoint, document boundary decisions are specified; implementation and real-platform proof remain NOT PROVEN.

## Current follow-up — source Docstring ownership alignment

Baseline: `c3367f842cb3d9595735d02d61261a1fbd6cd6b4`.

This follow-up supersedes the earlier outstanding source-Docstring drift notes above. The twelve previously identified drift items have been aligned, and `application/drawing_workflow.py` has also been clarified so that Application invokes and enforces Domain lifecycle decisions without owning their policy.

- Ports (`broker_metadata_port.py`, `market_data_port.py`, `terminal_port.py`, `desktop_port.py`, `repository_port.py`) now describe callable Protocol ownership only; data schemas remain with canonical Contracts/Domain types. No generic desktop/repository Contract is introduced.
- `contracts/drawing_plan.py` now describes data schemas only, not callable Protocols. `contracts/safety.py` explicitly remains gated until a concrete cross-layer consumer and non-duplicative schema are demonstrated.
- `safety/risk_validation.py` is limited to composing specialist validation outcomes; specialized modules retain their formulas and field-level rules.
- `adapters/metatrader/terminal_session.py` is limited to terminal-session observation; Application retains readiness, reconnection and recovery orchestration.
- `interaction/coordinate_clicks.py` validates coordinate provenance/freshness only; `mouse_actions.py` remains the sole pointer-command compiler.
- `interaction/chart_navigation.py` composes canonical command values into a navigation sequence; `mouse_actions.py` and `keyboard_actions.py` retain command compilation.
- `interaction/toolbar_navigation.py` builds only the toolbar-activation sub-sequence; `drawing_interactor.py` assembles the complete drawing sequence.
- `application/drawing_workflow.py` consumes Domain ownership/protection and operation-eligibility decisions; it does not classify ownership or define lifecycle policy.

At the historical checkpoint represented by this source-Docstring alignment note, the edits changed module Docstrings only and no executable definitions, tests, configuration, CI workflow, GAP status or platform-support claim. The statement that the repository had no executable tests is historical and is superseded by the following infrastructure follow-up and the current checkpoint recorded below.


### Follow-up after register 0.4.17 — first executable architecture guard and CPython CI matrix

Baseline: 83371b7ab67dd60bc83287ac1fd71eabce11188d.

- Replaced the empty tests/architecture/test_layer_boundaries.py with six standard-library unittest checks. They parse the complete source tree and enforce the currently approved inward dependency direction, no I/O imports in Domain/Contracts/Ports/Safety/Application/Intelligence/Interaction, no callable Protocols in Contracts, no data-model classes or module-level functions in Ports, and selected direct prohibitions on MT5 hidden channels and order-execution symbols.
- Populated .github/workflows/ci.yml with a CPython 3.13/3.14/3.15 matrix. It compiles source and architecture tests, then runs the static architecture suite. It has read-only repository permissions, bounded execution time and concurrency cancellation.
- Pinned actions/checkout v7.0.1 to 3d3c42e5aac5ba805825da76410c181273ba90b1 and actions/setup-python v7.1.0 to 6d4fd22b20465ccc0f7354476588e8df7c9ca0e0.
- Populated .python-version with 3.15.3. The CI matrix deliberately specifies each supported minor series separately, allowing the action to resolve its latest patch release.
- Exact CI run 51994481478 completed successfully on its own historical commit; it is not the current-HEAD evidence reference. The current HEAD run is recorded in the current repository checkpoint below.
- At that historical checkpoint this was the first executable test infrastructure, not an implementation milestone. The product source inventory then contained 197 files: 48 zero-byte and 149 Docstring-only; the separate `src/__init__.py` marker was outside the product package count. The AST checks guard declared syntax/import boundaries; passing them does not verify runtime behavior or capability.
- pyproject.toml and uv.lock remain empty by deliberate deferral: packaging backend, distribution metadata, dependency policy and lock generation have not yet been selected and independently validated. Do not mark packaging, dependency management, Ruff, Mypy or coverage as enforced.
- The previous 12-file Docstring-drift note is superseded by the read-back and atomic source-Docstring alignment commit 256498392fa0583f1732ed64b11726587b49bd66. No GAP status was changed by this infrastructure work.


### Latest verified repository evidence baseline — 2026-12-27

Baseline commit: `9b72ef384616f906cfcdf82d8042002e9dd24b75`  
Git tree: `e8cae144f6f54705fb22f461f024b21b33bbea4f`

- The source tree contains 199 tracked `src/*.py` files: the separate root `src/__init__.py` is zero-byte; the 198 product files comprise 47 zero-byte files, 145 Docstring-only files and six executable modules: `domain/market_data/temporal.py`, `domain/market_data/price_series.py`, `domain/analysis/finding.py`, `contracts/market_data.py`, `contracts/analysis.py` and `application/analysis_workflow.py`.
- The test tree contains 51 tracked Python files: 32 zero-byte, 13 Docstring-only and six executable test modules. They contain 21 temporal tests, 4 market-data identity/invariant tests, 8 Domain finding-model tests, 18 Contract-shape tests and 6 static architecture tests.
- CI run [52008415294](https://github.com/Mohammad8917/MetaTrader/actions/runs/52008415294) completed successfully for this exact commit. All CPython 3.13, 3.14 and 3.15 jobs passed compilation, unit-test discovery, contract-test discovery and static architecture guards.
- This is Domain value-model, Contract-shape, temporal-unit-test and static-guard evidence only. It does not prove Contract-to-Domain mapping, specialist producer/consumer integration, confluence policy, statistical independence, analytical validity, visual accuracy, drawing accuracy or real MT5 integration.
- `.python-version` contains `3.15.3`. `pyproject.toml` and `uv.lock` remain zero-byte. Dependency resolution, package build/install, Ruff, Mypy strict and coverage enforcement are not established.
- These counts and claims are scoped to the exact commit/tree above. Any later source/test tree change requires a fresh inventory and evidence read-back before the figures are reused.

## Domain analysis audit checkpoint — 2026-12-26

**Audit baseline:** branch `feature/chart-architecture-foundation`, commit `dc37bb41c9f78b22311ede5512ca26bff937ba76`. This checkpoint records a read-back audit of the existing Domain analysis ownership boundaries and the tracked test tree. It does not claim implementation completion.

### Confirmed ownership boundaries

- `market_structure.py` owns validated swing/structural-sequence findings, structural range/balance, structural breaks/breakouts and retest evidence. It does not own volatility measurement, trend-strength measurement, final regime classification or confirmed reversal decisions.
- `trend_analysis.py` owns trend direction, persistence, strength and invalidation/failure evidence. It does not own structural range/balance/retest or final regime/reversal classification.
- `volatility.py` owns volatility measurement and expansion/contraction evidence; low volatility alone does not establish a structural range.
- `market_bias.py` consumes independent findings for directional context; it is not the final market-regime classifier.
- `market_regime.py` remains the sole final regime classifier; `market_snapshot.py` aggregates an already classified regime and does not reclassify it.
- `price_action.py` owns local OHLC behavior; `chart_patterns.py` owns multi-swing formations. `support_resistance.py`, `supply_demand.py` and `liquidity.py` remain distinct concepts even where their zones overlap spatially.
- Same-scope specialist conflicts are classified by `analysis_conflicts.py`; aligned cross-timeframe conflicts are classified by `timeframe_reconciliation.py` after `multi_timeframe_alignment.py`. `confluence.py` aggregates only eligible compatible findings under the ANA-03 evidence-dependence policy; it neither resolves conflicts nor decides correlation independently.
- `entry_exit_levels.py` owns candidate-level calculations; `scenario.py` composes already produced levels with triggers and invalidation and must not recalculate them.
- Multi-timeframe responsibilities remain separate: `multi_timeframe.py` owns aggregate membership/completeness/provenance; `multi_timeframe_alignment.py` owns temporal alignment; `timeframe_reconciliation.py` owns agreement/divergence/conflict policy. `timeframe_analyzer.py` and `analysis_engine.py` coordinate rather than duplicate those Domain policies.

These are confirmed as documented ownership boundaries only. The reviewed source bodies do not provide executable evidence that these transformations or policies are implemented.

### Formula ownership and duplication finding

No executable specialist formula inventory can be produced from this baseline. The inspected specialist modules are empty or documentation-only; for example, `market_structure.py` explicitly states that no executable detection/classification algorithm is implemented, while `liquidity.py`, `momentum.py` and `trend_analysis.py` contain only short module docstrings. Consequently:

- No reusable derived measure can yet be assigned a verified formula owner from executable code.
- No consumer-to-formula call graph can be established.
- No duplicate executable formula can be confirmed or ruled out.
- Method-local intermediate calculations cannot be distinguished from reusable measures until actual implementations exist.

Do not invent a measure catalogue, formula, or consumer mapping to fill this evidence gap. Keep `GAP-ANA-01` and `GAP-ANA-02` **OPEN** until implementations and independent reference vectors exist.

### Test-owner audit

The live test tree contains these relevant paths and states:

| Existing test path | Read-back state | Permitted conclusion |
|---|---|---|
| `tests/unit/test_analysis_finding.py` | 20 executable Domain finding/assertion-model tests | Finding invariants and typed assertion values are executable; no conflict classification is implied |
| `tests/unit/test_analysis_workflow.py` | 18 executable Application finding/pairwise/assertion/freshness mapping tests | DTO-to-Domain preservation and fail-closed mapping are executable; no producer/consumer integration is implied |
| `tests/unit/test_confluence.py` | 22 executable Domain pairwise-policy, freshness-evidence and lineage tests | Covers conservative pairwise assessment only; not method independence or runtime integration |
| `tests/unit/test_analysis_reconciliation.py` | 14 executable same-scope assertion-conflict tests | Covers the isolated conservative conflict classifier only; not Confluence or timeframe reconciliation integration |
| `tests/unit/test_entry_exit_validation.py` | Empty | No executable candidate-level validation test |
| `tests/unit/test_support_resistance.py` | Empty | No executable support/resistance test |
| `tests/unit/test_multitimeframe_alignment.py` | Empty | No executable alignment test |
| `tests/unit/test_scenario_risk.py` | Empty | No executable scenario test |
| `tests/unit/test_market_data_invariants.py` | 4 executable tests | Covers canonical source-record and price-series identity invariants only |
| `tests/performance/test_chart_analysis_performance.py` | Empty | No executable analysis performance test |
| `tests/fixtures/market_data_fixtures.py` | Empty | No reusable market-data fixture corpus is present here |

The existing filenames are candidate locations, not accepted test ownership assignments. `tests/unit/test_analysis_workflow.py` now contains 16 executable tests for loss-preserving finding DTO-to-Domain mapping and Domain pairwise-assessment-to-Contract mapping; this proves isolated mapping behavior only, not producer/consumer workflow integration. No complete one-to-one specialist-method-to-test-owner crosswalk is established. In particular, no dedicated executable test owner is proven for market structure, trend, bias, momentum, volatility, price action, chart patterns, supply/demand, liquidity, analysis conflicts or specialist coverage/eligibility. `tests/unit/test_confluence.py` is now present as the dedicated ANA-03 Domain policy test owner with 22 executable methods at the pairwise-assessment/freshness-integration checkpoint; it does not establish specialist-method coverage or runtime integration. `tests/unit/test_temporal.py` was created after this audit checkpoint and is covered by the later temporal implementation checkpoint below. Do not treat AST architecture tests, Docstrings, empty files, mocks or test names as behavioral coverage.

### Closure rule

Before closing `GAP-ANA-01`, each implemented specialist method must have one versioned method definition, one canonical source-measure owner for every reusable formula it consumes, an explicit consumer mapping, and one explicit test owner with executable hand-calculated positive/negative/boundary/missing/stale/conflict vectors. Before closing `GAP-ANA-02`, every genuinely reusable measure must map to exactly one existing formula owner; method-local intermediates must be explicitly excluded; duplicate formulas must be checked across consumers. Numerical correctness and analytical validity require independent reference evidence, not merely unit-test presence.

**Checkpoint disposition at the historical audit baseline:** documented ownership boundaries are confirmed; formula ownership, consumer mapping, and specialist test ownership remain unproven; `GAP-ANA-01`, `GAP-ANA-02`, `GAP-ANA-04`, `GAP-ANA-05` and `GAP-ANA-06` remain **OPEN**. No source code or production module was authorized by that historical audit record. The temporal implementation performed later is recorded separately below; ANA-03 confluence remains future work.


## Temporal implementation checkpoint — 2026-12-26

**Exact baseline:** branch `feature/chart-architecture-foundation`; commit `4cdcaf6a141e867271316b6ed4e59d37b09652e7`; tree `f3f90f817aceb13081df89a5c33a33930c97265e`.

- The existing `src/mt5_human/domain/market_data/temporal.py` now contains typed, immutable temporal value semantics: explicit aware-instant normalization, explicit ZoneInfo fold handling, nonexistent/ambiguous local-time rejection, half-open intervals, strict interval overlap, caller-supplied-reference elapsed-time calculation, and distinct event/observation/ingestion provenance.
- `tests/unit/test_temporal.py` contains 15 executable unittest methods covering offset equivalence, naive rejection, DST ambiguity/nonexistence, interval ordering and half-open boundaries, overlap symmetry, temporal-role separation, deterministic age, bounded ordering/overlap properties and a source-level no-clock/no-I/O guard.
- The CI workflow now compiles all source and test files, runs `tests/unit` and then the architecture guards for each of CPython 3.13, 3.14 and 3.15. Run [52004998808](https://github.com/Mohammad8917/MetaTrader/actions/runs/52004998808) succeeded on the exact commit; all three matrix jobs and all three test/compile steps passed.
- The change set was limited to the existing temporal Domain module, its approved unit-test owner and the CI workflow. No Contract, Port, confluence, analysis-conflict or platform adapter was added or altered.
- This is implementation and unit-test evidence for the temporal primitives only. It does not establish that Contracts carry the required provenance fields, that confluence enforces series identity before using interval overlap, that freshness/session/alignment policies are integrated, or that statistical independence has been validated.
- `GAP-TEMP-01` remains **OPEN** pending independent code review, boundary/integration review, any additional edge cases identified by that review, and confirmation that the canonical Contract mapping consumes these primitives without duplicate time semantics. ANA-03 remains **OPEN**; no pair is eligible for positive INDEPENDENT disposition until method-specific validation evidence exists.


### Temporal timezone-hardening follow-up — 2026-12-26

**Exact code baseline:** commit `79f2ba8dbcb8085ff6d2b49b16bca46c141574df`; tree `b35911e8247962a51c47d4aea4b0149e59414cec`.

- The temporal boundary now accepts only standard-library `ZoneInfo` named zones and fixed-offset `datetime.timezone` instances. Other custom `tzinfo` implementations are rejected because their DST ambiguity/nonexistence behavior cannot be safely inferred by this implementation.
- Added one executable rejection test; the approved temporal test owner now contains 16 unittest methods.
- CI run [52005274181](https://github.com/Mohammad8917/MetaTrader/actions/runs/52005274181) succeeded for the exact code commit. Each CPython 3.13/3.14/3.15 job passed compilation, unit tests and static architecture guards.
- This is a conservative input-boundary restriction, not a claim that every timezone database/version or external timestamp source has been validated. Source clock, timezone identity and timezone-database provenance still require explicit Contract-level representation and review.


### Historical Contract schema checkpoint — 2026-12-26 (superseded by the later 2026-12-27 checkpoint)

**Historical code baseline:** branch `feature/chart-architecture-foundation`; commit `ebf7557e2350bac3f27be33451c80567da078b52`; tree `fc1fa459c4b66403deee25d13f314cce526c93ea`.

- The existing `contracts/market_data.py` now owns immutable, platform-neutral references for source records, input-series revisions, market-observation provenance, per-timestamp source clock/timezone metadata, event/observation/ingestion roles, temporal interval endpoints and explicit result states.
- The existing `contracts/analysis.py` now owns immutable finding/claim/method/measure references, inspectable method parameters, parent-finding lineage, source-observation and evidence references, exact temporal scope, provenance completeness, specialist-specific confidence metadata, and pairwise dependency outcomes with policy/version/reason-code and target-claim references.
- Market-data identity types are imported by the analysis Contract from the canonical market-data Contract. No universal identifier module, duplicate temporal Contract, new Port, acquisition adapter or Domain policy was added.
- Tuple-only collection boundaries are enforced so frozen Contract instances cannot be made mutable by passing list containers. Temporal meaning, timezone validation, lineage graph validation, pairwise dependency decisions and confidence calibration remain Domain responsibilities.
- `tests/contract/test_market_data_contracts.py` contains 8 executable contract-shape tests; the newly created `tests/contract/test_analysis_contracts.py` contains 9. CI now discovers `tests/contract` on all supported CPython matrix versions.
- CI run [52007267088](https://github.com/Mohammad8917/MetaTrader/actions/runs/52007267088) succeeded for the exact code commit across CPython 3.13/3.14/3.15.
- This proves the Contract shapes and their current test vectors only. No consumer mapping, source acquisition, confluence algorithm, lineage graph validation, positive INDEPENDENT disposition, confidence calibration or runtime integration is established. ANA-03 remains **OPEN** until its Domain policy, consumer integration, labelled validation and independent evidence are complete.


## Canonical provenance Contract implementation checkpoint — 2026-12-27

**Exact code baseline:** branch `feature/chart-architecture-foundation`; commit `5a06bffa3e5ed4b4bf209470ece538da249af14c`; tree `efcd268ff123a579fede3d6f8606afc85deac4e8`.

- The existing `contracts/market_data.py` owns immutable, platform-neutral references for source records, input-series revisions, market-observation provenance, per-timestamp source clock/timezone metadata, event/observation/ingestion roles, temporal interval endpoints, explicit field states (`present`, `absent`, `unknown`, `not_applicable`, `redacted`) and explicit result states.
- The existing `contracts/analysis.py` owns immutable finding/claim/method/measure references, inspectable method parameters, versioned upstream-measure references, parent-finding lineage, source-observation and evidence references, exact temporal scope, provenance completeness/field states, specialist-specific confidence metadata, and pairwise dependency outcomes with scope revision, target-claim revision, policy/version and stable reason codes.
- Market-data identity types and provenance-field state types are reused from the canonical market-data Contract by the analysis Contract. No universal identifier module, duplicate temporal Contract, new Port, acquisition adapter or Domain policy was added.
- Tuple-only collection boundaries are enforced so frozen Contract instances cannot be made mutable by passing list containers. Temporal meaning, timezone validation, lineage graph validation, pairwise dependency decisions and confidence calibration remain Domain responsibilities.
- `tests/contract/test_market_data_contracts.py` contains 8 executable contract-shape tests; the newly created `tests/contract/test_analysis_contracts.py` contains 10. CI discovers `tests/contract` on all supported CPython matrix versions.
- CI run [52007611807](https://github.com/Mohammad8917/MetaTrader/actions/runs/52007611807) succeeded for the exact code commit across CPython 3.13/3.14/3.15.
- This proves the Contract shapes and their current test vectors only. No consumer mapping, source acquisition, confluence algorithm, lineage graph validation, positive INDEPENDENT disposition, confidence calibration or runtime integration is established. ANA-03 remains **OPEN** until its Domain policy, consumer integration, labelled validation and independent evidence are complete.


## Canonical Domain finding model implementation checkpoint — 2026-12-27

**Exact code baseline:** branch `feature/chart-architecture-foundation`; commit `9b72ef384616f906cfcdf82d8042002e9dd24b75`; tree `e8cae144f6f54705fb22f461f024b21b33bbea4f`.

- The newly created `domain/analysis/finding.py` owns the canonical immutable Domain finding model, including finding identity/revision, target claim/revision, explicit instrument/timeframe scope, method and measure versions/parameters/upstream references, parent findings, source/evidence references, provenance completeness/field states and specialist-specific confidence metadata.
- The existing `domain/market_data/price_series.py` now owns immutable source-record and price-series identity/revision value objects. The Domain finding model reuses these and the canonical temporal value objects; it does not import Contracts.
- `AnalysisFinding` rejects input-series references whose instrument or timeframe identity/revision differs from the finding's explicit scope. This prevents a timestamp-overlap comparison from accidentally crossing instrument/timeframe boundaries.
- The existing `domain/market_data/temporal.py` now also preserves each source timestamp's clock ID, timezone ID, timezone-database version and supplied UTC offset; interval endpoints retain their individual provenance while the semantic interval remains half-open.
- `tests/unit/test_analysis_finding.py` contains 8 executable Domain-model tests; the existing `tests/unit/test_market_data_invariants.py` now contains 4 source/series identity tests; `tests/unit/test_temporal.py` contains 21 temporal/provenance tests.
- CI run [52008415294](https://github.com/Mohammad8917/MetaTrader/actions/runs/52008415294) succeeded for the exact code commit on CPython 3.13/3.14/3.15.
- This establishes value-model behavior and scope invariants only. It does not implement `domain/analysis/confluence.py`, graph-cycle/dangling-reference validation, the Contract-to-Domain mapping boundary, producer/consumer integration or any positive INDEPENDENT disposition. ANA-03 remains **OPEN**.



## Analysis temporal-contract reconciliation checkpoint — 2026-12-27

**Exact code baseline:** branch `feature/chart-architecture-foundation`; commit `8f5f5549bde506d59e4798daec8d5ad59845f7aa`; tree `dba57ceaa5fb50cf807626a880bfc353954188eb`.

- `contracts/analysis.py` now carries the canonical `MarketTemporalProvenance` object instead of a single optional reference interval. Event, observation and ingestion timestamps remain distinct, and the optional reference interval is retained without redefining market-data timestamp/interval schemas.
- `contracts/market_data.py` now carries `ambiguous_fold: Literal[0, 1] | None` on each neutral timestamp. This preserves the exact DST fold evidence required by `domain/market_data/temporal.py`; the Contract does not decide whether a supplied fold is valid.
- `tests/contract/test_analysis_contracts.py` verifies preservation of all three clock roles; `tests/contract/test_market_data_contracts.py` verifies explicit fold preservation. The Contract suites contain 10 analysis tests and 9 market-data tests respectively.
- These are schema and round-trip-field-preservation checks only. They do not implement Contract-to-Domain mapping, timezone validation at the Domain boundary, consumer integration or confluence policy. GAP-ANA-03 and GAP-TEMP-01 remain OPEN.


### Contract-to-Domain finding mapping ownership decision — 2026-12-27

The existing `application/analysis_workflow.py` is the single mapping boundary: it accepts neutral finding DTOs, converts them losslessly into canonical Domain value objects, and maps Domain pairwise assessments into the existing neutral pairwise Contract. Comparison/policy IDs and revisions are supplied explicitly by Application context; Domain must not import Contracts, Contracts must not import Domain, and `intelligence/analysis_engine.py` must not create a competing mapper. No new production mapper module is authorized. The approved test-only owner `tests/unit/test_analysis_workflow.py` now contains 16 executable tests. Mapping must preserve every identity/revision, method/measure parameter, parent/source/evidence reference, scope, field state, confidence metadata and temporal role/fold; unsupported interval boundaries and invalid Domain invariants must fail closed. This ownership decision does not claim implementation or consumer integration.


## Contract-to-Domain finding mapping implementation checkpoint — 2026-12-27

**Exact code baseline:** branch `feature/chart-architecture-foundation`; commit `c19eeb3069592e5567d6fbfb624ed6ba69b1815e`; tree `6178b6bfc0102caf47efea327fbb52b603021cd7`.

- The existing `application/analysis_workflow.py` now implements `to_domain_analysis_finding`, the sole loss-preserving mapping boundary from neutral Contract DTOs to canonical Domain finding values. It maps finding/claim/scope identities and revisions; method and measure versions, parameters and upstream references; parent findings; source observations, evidence, source records and input-series identities; completeness/field states; specialist confidence metadata; event/observation/ingestion timestamps; reference interval endpoints; and explicit DST fold provenance.
- The mapper rejects unsupported interval closure and invalid Literal values. Domain constructors enforce timezone, fold, UTC-offset, interval-order, confidence-finiteness and finding-scope invariants. Domain remains free of Contract imports; no second mapper or new production module was introduced.
- `tests/unit/test_analysis_workflow.py` contains 15 executable tests covering full-field preservation and pairwise result mapping and negative cases for scope mismatch, unsupported interval closure, missing DST fold, naive timestamps, timezone identity mismatch, non-finite confidence, missing temporal container, invalid Literal values and missing pairwise policy identity.
- Recursive Git tree read-back at the exact tree above confirms 199 tracked `src/*.py` files (198 product files): 47 zero-byte, 145 Docstring-only and six executable modules. It confirms 52 tracked test Python files: 32 zero-byte, 13 Docstring-only and seven executable modules.
- CI run [52046369719](https://github.com/Mohammad8917/MetaTrader/actions/runs/52046369719) passed compilation, unit tests, contract tests and architecture guards on CPython 3.13, 3.14 and 3.15.
- This proves the isolated conversion function and its tested invariants only. No live specialist producer, `analysis_engine` consumer chain, confluence policy, graph validation, labelled independence evidence or runtime MT5 analysis is established. GAP-ANA-03 remains **OPEN**.


## Pairwise dependency result-contract hardening checkpoint — 2026-12-27

**Exact code baseline:** branch `feature/chart-architecture-foundation`; commit `0fea00ea7e58aa19bf83ace34949044e11919ace`; tree `b5ad2e8d28f8aca5ae7b9fa33a3b9455bf9c3ad3`.

- `contracts/analysis.py` now defines `DependencyReasonEvidence`: each reason code must have its own record containing supporting evidence references or explicit input-field paths. This prevents a flat reason-code list from losing which source supports which conclusion.
- `validation_evidence` remains separate from reason-supporting evidence. A positive `independent` outcome structurally requires exactly `INDEPENDENCE_VALIDATED`, non-empty validation evidence and no shared-lineage reason; `dependent` requires a shared-lineage reason; `unknown` cannot carry a known dependent reason. Self-comparison, duplicate reasons and incomplete reason-evidence coverage are rejected.
- The Contract uses the full canonical `AnalysisScopeReference` as `comparison_scope`; it does not reduce comparison scope to separate ID/revision strings. Pairwise outcomes therefore preserve instrument and timeframe identities and revisions as one typed value.
- The intermediate design considered four reason codes; the final schema retains only `LINEAGE_DUPLICATE_IDENTITY` and `LINEAGE_PROVENANCE_INCONSISTENT`. `TARGET_CLAIM_MISMATCH` and `ANALYSIS_SCOPE_MISMATCH` are not pairwise reason codes: findings must have exactly equal `TargetClaimIdentity` and `AnalysisScopeIdentity` (including revisions) to be candidates, and mismatched pairs are excluded before comparison.
- `tests/contract/test_analysis_contracts.py` now contains 15 executable schema tests, including per-reason evidence coverage and fail-closed independent-disposition consistency.
- CI run [52046683202](https://github.com/Mohammad8917/MetaTrader/actions/runs/52046683202) passed compilation, unit tests, contract tests and architecture guards on CPython 3.13, 3.14 and 3.15.
- This is Contract result-shape and structural-consistency evidence only. No Domain confluence classifier, graph traversal, method-pair validation evidence or positive INDEPENDENT runtime result exists. GAP-ANA-03 remains **OPEN**.


## Canonical Domain finding-invariant hardening checkpoint — 2026-12-27

- The existing `domain/analysis/finding.py` remains the sole canonical Domain owner for immutable analysis finding/provenance values. It now independently validates the supported observation-kind, completeness and provenance-field-state values; the Application mapper is no longer the only enforcement point for these choices.
- Provenance rejects duplicate field paths and duplicate missing-reason codes. Method parameters accept only the declared scalar value types and reject non-finite floats. Confidence rejects Boolean and non-numeric values as well as non-finite numeric values.
- Four additional executable tests were added to the existing `tests/unit/test_analysis_finding.py`; that file now contains 12 tests. No production module or test-owner file was added.
- Source commit: `e1fd5b6072b47aa12423f46e9c1f34273ccea91f`; test commit: `5acdd1fa862bcf45486876674f313224f05882f4`. CI run [52047682678](https://github.com/Mohammad8917/MetaTrader/actions/runs/52047682678) passed all three Python 3.13/3.14/3.15 jobs, including compilation, unit tests, contract tests and static architecture guards.
- This does not establish lineage graph integrity, Confluence classification, method-pair independence, freshness/conflict producers or real MT5 chart analysis. GAP-ANA-03 remains **OPEN**.


## Confluence lineage-graph validation implementation checkpoint — 2026-12-27

**Exact source/test baseline:** branch `feature/chart-architecture-foundation`; source commit `b36a231a0ba1a460fa6c3907880327576e749267`; test commit `97b695bc7ed7450f125e06465c68ea31dcecec29`; documentation checkpoint commit `4169cc89280c8d225472978dc7f4d56acb63065f`.

- The existing `domain/analysis/confluence.py` now owns a pure, deterministic structural validator for caller-supplied finding/measure lineage snapshots. It detects duplicate Finding identities, dangling parent references, exact-revision mismatches, Finding cycles, conflicting Measure definitions under one identity, dangling/mismatched upstream Measure references and Measure cycles.
- Graph traversal uses iterative DFS rather than recursive traversal. Identical shared Measure definitions are allowed; conflicting definitions with the same Measure identity are reported.
- The API requires an explicit `closure_complete` Boolean attestation. When false, it emits `INCOMPLETE_GRAPH_SNAPSHOT` and classifies absent parent/Measure references as unresolved, never as dangling. This flag is a caller assertion, not independent proof that the supplied snapshot is complete.
- The existing approved test owner `tests/unit/test_confluence.py` now contains 15 executable test methods at test commit `97b695bc7ed7450f125e06465c68ea31dcecec29`, covering clean acyclic graphs, duplicate identities, missing and revision-mismatched references, Finding/Measure cycles, conflicting versus shared Measure definitions, incomplete snapshots and strict input types.
- No new production module, Contract, Port, adapter, mapper or alternate test owner was created. No pairwise dependency classification, source/evidence overlap assessment, freshness/conflict integration or positive independence decision is implemented by this checkpoint.
- CI for the final branch HEAD has not yet been independently confirmed. Do not treat source read-back or test-file presence as passing execution evidence. GAP-ANA-03 remains **OPEN**.


## Canonical Finding nested-input and duplicate-reference hardening — 2026-12-27

**Exact code/test baseline:** branch `feature/chart-architecture-foundation`; commit `68fd1b555e545b5faca0d2a5ef61a84b8f6f5403`.

- The existing `domain/analysis/finding.py` now validates the runtime type of every member in typed tuple collections for method parameters, upstream measure identities, source observations, evidence references, source records, input-series identities, provenance field states, missing-reason codes, Finding measures and parent identities. It also validates the required nested value-object types before dereferencing them.
- Exact duplicate source-observation, evidence, source-record and input-series references are rejected. Duplicate parent Finding identities and duplicate Measure identities within one Finding are rejected. Distinct field-level references remain distinct because full immutable reference values are compared.
- The existing test owner `tests/unit/test_analysis_finding.py` now contains 16 executable test methods, including malformed nested-member, malformed Finding reference, duplicate parent/Measure and duplicate exact provenance-reference cases. No new production module or test-owner file was created.
- CI run [52049279894](https://github.com/Mohammad8917/MetaTrader/actions/runs/52049279894) completed with `success`; all CPython 3.13, 3.14 and 3.15 jobs passed compilation, unit tests, contract tests and architecture guards on the exact code/test commit.
- This hardens the canonical Domain value boundary and prevents malformed nested collections from leaking accidental attribute errors into lineage validation. It does not implement Pairwise dependency classification, source/evidence overlap assessment, series-interval dependency rules, stale/conflict producers, method-pair independence validation, Contract mapping or analysis-engine consumption. GAP-ANA-03 remains **OPEN**.


## Pairwise Confluence assessment implementation checkpoint — 2026-12-27

**Exact source/test baseline:** branch `feature/chart-architecture-foundation`; implementation commit `711ae474ca6dd8a28f5646f7fafcaf9b43fd9bec`; hardening commit `8f3d6391c5626004048c5a9613c6ba24c7ec40cf`.

- The existing `domain/analysis/confluence.py` now owns a pure pairwise Domain assessment alongside the existing graph validator. No new production module, Contract, Port, adapter, mapper or alternate test owner was created.
- The assessment is restricted to exactly equal target-claim and instrument/timeframe scope identities, including revisions. Scope/claim mismatches are excluded. Inputs are canonically ordered to preserve pair symmetry; comparisons are evaluated independently and are not transitively collapsed.
- Verified positive dependence currently covers shared source observations/evidence artifacts by immutable origin identity, exact shared source records, resolved common Finding ancestry, resolved shared Measure/upstream-Measure lineage and half-open interval overlap on an exactly equal full PriceSeriesIdentity.
- Hardening prevents unresolved shared parent references, conflicting Measure definitions, unresolved Measure references and duplicate Finding identities from being counted as positive shared derivation. Graph validation is scoped to the compared pair's reachable ancestor closure; unrelated malformed graph nodes do not poison that pair.
- The assessment emits only `dependent` or `unknown`. It never emits `independent`; without positive lineage evidence it records `INDEPENDENCE_VALIDATION_INSUFFICIENT`. It does not read the clock, acquire data, combine confidence, resolve conflicts or classify freshness.
- The existing `tests/unit/test_confluence.py` now contains 17 executable test methods. In addition to the prior graph-integrity cases, it covers pair symmetry and non-transitivity, primary-origin and source-record overlap, shared parent/ancestor and upstream Measure lineage, exact-series interval overlap, adjacency, unrelated series, incomplete closure, scope exclusion, unresolved common references and conflicting Measure definitions.
- CI run [52057157980](https://github.com/Mohammad8917/MetaTrader/actions/runs/52057157980) completed with `success` for the exact hardening commit on CPython 3.13, 3.14 and 3.15; compilation, unit tests, contract tests and static architecture guards passed.

**Still open:** common-causal-input detection; freshness and same-scope conflict producer integration; Application mapping to `PairwiseDependencyOutcome`; authoritative graph-closure construction/proof; method-pair validation and any positive `INDEPENDENT` outcome; analysis-engine consumer integration; labelled empirical validation; confidence calibration; and end-to-end visual-only MT5 analysis. Historical test-owner statements above are retained only where explicitly tied to their dated audit checkpoint. GAP-ANA-03 remains **OPEN**.


## Application pairwise Confluence result-mapping checkpoint — 2026-12-27

**Exact source/test baseline:** branch `feature/chart-architecture-foundation`; Application mapper commit `eacbc963aa0ec90e53687bbdb121e9d1eee754f6`; final test-fixture correction commit `507484a537325b761cf71b476f44eb6f9ee538cd`.

- The existing Application owner `application/analysis_workflow.py` now maps the Domain `PairwiseDependencyAssessment` to the existing neutral Contract `PairwiseDependencyOutcome`. No new module or Contract was added.
- The mapper requires explicit non-empty comparison ID/revision and policy ID/version; it preserves left/right immutable finding revisions, target claim, full instrument/timeframe scope, disposition, reason codes, and every per-reason evidence reference and input-field path.
- The mapper sets `validation_evidence=()`. It does not create, infer or claim method-pair validation evidence. Since the Domain assessment currently emits only `dependent` and `unknown`, the mapper cannot emit `independent`.
- The existing `tests/unit/test_analysis_workflow.py` now contains 15 executable tests. Three new cases cover dependent-result mapping with reason evidence preservation, unknown-result mapping without invented validation evidence, and rejection of missing policy identity.
- CI run [52057466187](https://github.com/Mohammad8917/MetaTrader/actions/runs/52057466187) completed with `success` for the final test commit on CPython 3.13, 3.14 and 3.15; compilation, unit tests, contract tests and static architecture guards passed.

**Still open:** no analysis-engine consumer chain invokes the mapper/policy end-to-end; caller-supplied graph closure is not independently proven; common-causal-input detection is absent; method-pair independence validation and empirical validation are absent; no positive `INDEPENDENT` result is justified. Freshness and same-scope conflict integration were completed in later dated checkpoints below. GAP-ANA-03 remains **OPEN**.


## Deterministic market-data freshness implementation checkpoint — 2026-12-27

**Exact source/test baseline:** branch `feature/chart-architecture-foundation`; commit `ceb4d5e8eb1f495f87b2a7ff3b29b9cb0b993344`.

- The existing `domain/market_data/data_freshness.py` now implements explicit, versioned freshness thresholds and deterministic `current`/`stale`/`expired`/`unknown` outcomes using canonical `SourceTimestamp` and `age_at` semantics.
- The caller supplies both threshold durations, the policy ID/version, observed timestamp and reference timestamp. No hard-coded market-age assumptions or system-clock reads are introduced.
- Missing and future timestamps remain `unknown`; exact boundary behavior is tested. The assessment preserves source/reference timestamp provenance and the policy identity/version.
- The existing `tests/unit/test_market_data_freshness.py` now contains 11 executable tests. No new module or test-owner path was created.
- CI run [52057734849](https://github.com/Mohammad8917/MetaTrader/actions/runs/52057734849) completed successfully on CPython 3.13, 3.14 and 3.15; compilation, unit tests, contract tests and static architecture guards passed.

**Historical status at this checkpoint:** freshness had not yet been passed into Confluence. This was superseded by the later Pairwise freshness-evidence integration checkpoint below (CI run [52058013773](https://github.com/Mohammad8917/MetaTrader/actions/runs/52058013773)). Freshness policy is still not a same-timeframe stream-state machine and does not prove that any real source timestamp is trustworthy. GAP-ANA-03 and GAP-TEMP-01 remain **OPEN**.


## Pairwise freshness-evidence integration checkpoint — 2026-12-27

**Exact source/test baseline:** branch `feature/chart-architecture-foundation`; Confluence integration commit `6479293ca6c3a9f7317a46d54b5f851e1abf6dce`; evidence/test hardening commit `627646d8d04376736dc9281efb841cb914ca894d`; Application Contract mapping test commit `fdcb71391d5d4cfb1d11711d0cc9dfbf2f6dcc69`.

- The existing Confluence owner accepts optional freshness assessments keyed by exact compared Finding identities. It rejects duplicate or unrelated assessments.
- Stale/expired inputs yield `INPUT_STALE` with evidence paths preserving status/reason, source/reference timestamp and freshness policy identity/version. Unknown freshness remains unknown and is preserved as insufficient-validation evidence. Current freshness is not independence evidence.
- The existing Application mapper preserves the stale reason and per-reason evidence in the existing Contract result. No new module, Contract, Port or adapter was added.
- `tests/unit/test_confluence.py` now contains 21 executable tests; `tests/unit/test_analysis_workflow.py` now contains 16 executable tests. The latter includes a stale-freshness-to-Contract mapping case.
- CI run [52058013773](https://github.com/Mohammad8917/MetaTrader/actions/runs/52058013773) passed all CPython 3.13, 3.14 and 3.15 jobs, including compilation, unit tests, contract tests and static architecture guards.

**Still open:** no authoritative acquisition/trust proof for source timestamps; freshness is caller-supplied and not mandatory for every finding. The typed assertion Contract/Domain model and isolated conservative same-scope conflict classifier now exist, but there is no method-compatibility registry, no numeric comparator semantics, no Confluence conflict integration and no `SAME_SCOPE_CONFLICT_UNRESOLVED` Contract emission. The executable reconciliation tests prove only the isolated classifier. GAP-ANA-03 remains **OPEN**.


## Pairwise freshness evidence hardening checkpoint — 2026-12-27

**Exact source/test baseline:** branch `feature/chart-architecture-foundation`; commit `8e2348ad90bc9a51deb2ffd900f72bb804eaf8f8`.

- Unknown freshness is preserved in `INDEPENDENCE_VALIDATION_INSUFFICIENT` evidence even when a separate positive lineage reason makes the pair `DEPENDENT`. This prevents a known dependency from hiding an independent data-quality limitation.
- Stale/expired inputs continue to add `INPUT_STALE`; current freshness is not treated as independence validation.
- The existing `tests/unit/test_confluence.py` now contains 22 executable tests, including the dependent-pair/unknown-freshness edge case.
- CI run [52058127302](https://github.com/Mohammad8917/MetaTrader/actions/runs/52058127302) passed CPython 3.13, 3.14 and 3.15, including compilation, unit tests, contract tests and static architecture guards.

**Boundary remains:** caller-supplied freshness evidence only; no proof that every finding has a freshness assessment or that a source timestamp is truthful. GAP-ANA-03 remains **OPEN**.


## Typed assertion model and isolated same-scope conflict classifier — 2026-12-27

**Exact source/test baseline:** branch `feature/chart-architecture-foundation`; typed assertion schema and Application mapping commit `c6709a3879cad24d282a0dae436a4385bb2fe37c`, missing Domain temporal import correction `b1a95061b6d9b4ba661bffbb0fba78a3f48c49c2`, and isolated conflict classifier/test commit `45088e6a497ce28e141ea5575b0e4caa93b4ff1d`.

- The existing Contract and Domain Finding owners now define versioned proposition identity, explicit conclusion stance, tagged categorical/Boolean/numeric/numeric-range values, evidence references and optional exact reference interval. The Application mapper preserves this data losslessly.
- The existing `domain/analysis/analysis_conflicts.py` owns a pure, conservative same-scope classifier. It compares exact target claim, proposition, instrument/timeframe scope and reference interval; it requires identical method identity/parameters, explicit current freshness for both findings, non-empty evidence and identical typed values.
- Opposing decisive stances yield `conflict`; same decisive stance and identical value yield `consistent`. Missing, stale, ambiguous, incompatible or unvalidated conditions fail closed to `unresolved`; mismatched target/scope/proposition is outside the classifier.
- Numeric tolerance, rounding, unit conversion and cross-method compatibility are deliberately not invented. The classifier is now consumed by Domain Confluence, and the resulting `SAME_SCOPE_CONFLICT_UNRESOLVED` reason is preserved through the existing Application pairwise mapper and Contract reason-code schema.
- Existing tests: 20 Domain Finding tests, 18 Application mapping tests and 14 same-scope conflict tests. No new test-owner path was created.
- CI run [52058759845](https://github.com/Mohammad8917/MetaTrader/actions/runs/52058759845) passed all three CPython 3.13/3.14/3.15 jobs, including compilation, unit tests, contract tests and architecture guards.

**Still open:** caller-supplied freshness is not proof of source timestamp truth; freshness is not mandatory for every finding; no method compatibility registry or numeric comparison semantics; no timeframe reconciliation integration or end-to-end analysis consumer chain. GAP-ANA-03 remains **OPEN**.


## Same-scope conflict gating in pairwise Confluence — 2026-12-27

**Exact source baseline:** branch `feature/chart-architecture-foundation`; integration commit `e95d88d9dbf187a2f37bbd16ec55695bdc7331a4`.

- `domain/analysis/confluence.py` now calls the existing pure same-scope classifier for exact target/scope pairs and records both opposing conflicts and unresolved comparisons as `SAME_SCOPE_CONFLICT_UNRESOLVED` with the classifier's reason and source evidence/input paths.
- The existing Application mapper and Contract reason-code schema preserve this reason without fabricating `validation_evidence`; the disposition remains `unknown` unless positive lineage proves `dependent`. No `independent` outcome is introduced.
- A consistent assertion pair adds no conflict-blocking reason, but it does not prove independence. Missing assertions and freshness remain unresolved and block independent-contribution credit.
- CI run [52059071010](https://github.com/Mohammad8917/MetaTrader/actions/runs/52059071010) exposed one stale Application expectation: the test omitted the newly required unresolved-conflict reason. That run failed in unit tests on CPython 3.13, 3.14 and 3.15; this is recorded as a failed validation, not a pass.

**Still open:** authoritative freshness acquisition/trust, mandatory freshness coverage, method-pair compatibility validation, numeric comparison semantics, timeframe reconciliation, and end-to-end analysis consumer chain. GAP-ANA-03 remains **OPEN**.


## Same-scope conflict assessment invariant hardening — 2026-12-27

**Exact source/test baseline:** branch `feature/chart-architecture-foundation`; parent `e9a51698f386d3e6dbe030cc9896bfe6025085b7`.

- `ConflictAssessment` now rejects unknown reason codes, incoherent status/reason combinations, non-canonical finding-pair ordering, empty input-path evidence, and decisive conflict/consistent results without source evidence.
- Existing reconciliation tests now exercise invalid value-object construction and pair-order symmetry. No new module or test-owner path was introduced.
- At this checkpoint, CI validation was pending. The subsequent hardened baseline `fa6e4520fd4f91ef7134c9b8df2509047e90e1c2` passed CI run [52059333848](https://github.com/Mohammad8917/MetaTrader/actions/runs/52059333848) across Python 3.13, 3.14 and 3.15.

GAP-ANA-03 remains **OPEN**.


## Proposition identity boundary correction — 2026-12-27

- Reconciled the documented exact-proposition comparison boundary with runtime behavior: a different proposition ID or revision now returns `None` (not an unresolved conflict assessment), so unrelated propositions do not create a false Confluence conflict blocker.
- The existing `tests/unit/test_analysis_reconciliation.py` test was updated to assert domain exclusion. No new module or test-owner path was introduced.
- The preceding hardening baseline `fa6e4520fd4f91ef7134c9b8df2509047e90e1c2` passed CI run [52059333848](https://github.com/Mohammad8917/MetaTrader/actions/runs/52059333848) on Python 3.13/3.14/3.15. Validation of this correction is pending; GAP-ANA-03 remains **OPEN**.


- The existing `tests/unit/test_confluence.py` now additionally verifies that different proposition identities do not produce a same-scope conflict blocker. This is consumer-path regression evidence only; it does not establish pairwise independence.
- CI run [52059766328](https://github.com/Mohammad8917/MetaTrader/actions/runs/52059766328) passed all Python 3.13, 3.14 and 3.15 jobs after the classifier and consumer-boundary correction.


- analysis_conflicts.py now fails closed for every in-scope same-proposition assertion pair after checking assertion, interval, evidence, freshness, stance and typed-value prerequisites: caller-declared method ID/version/family/parameters do not bind the producer to an approved immutable implementation, so the result remains unresolved under METHOD_COMPARISON_UNVALIDATED even when all declared fields match.
- Existing test owners tests/unit/test_analysis_reconciliation.py and tests/unit/test_confluence.py prove that opposing and aligned assertions, exact-typed parameters and cross-type parameter values cannot produce a decisive conflict/consistency result or remove the Confluence blocker without method implementation provenance. No new module or test owner was created.
- This conservative runtime gate intentionally suspends decisive same-scope conflict/consistency classification until producer-to-implementation provenance is implemented and independently verified. GAP-ANA-03 remains OPEN.


- CI run [52060151455](https://github.com/Mohammad8917/MetaTrader/actions/runs/52060151455) initially failed in the exact-typed control test because both fixture findings had the same supporting stance while the test expected a conflict. The fixture was corrected to use opposing stances. The failed run is retained as historical evidence; corrected CI run [52060212218](https://github.com/Mohammad8917/MetaTrader/actions/runs/52060212218) passed Python 3.13, 3.14 and 3.15.


## Method implementation provenance checkpoint — 2026-12-27

The current Contract/Domain method identity is declaration metadata; the Application mapping owner preserves it but does not authenticate the producing implementation. The exact unresolved provenance boundary and its acceptance requirements are recorded exclusively in [the Chart, Drawing and Analysis Specification](CHART_DRAWING_ANALYSIS_SPECIFICATION.md#method-implementation-provenance-and-declared-identity-boundary-2026-12-27). No new file owner, registry, Contract, Port or test owner is introduced by this checkpoint. The existing `finding.py`, `contracts/analysis.py`, `application/analysis_workflow.py`, and `analysis_conflicts.py` retain their current responsibilities; their declared-identity fields must not be described as implementation-authenticity evidence. GAP-ANA-03 remains **OPEN**.


## Runtime fail-closed method provenance gate — 2026-12-27

The existing classifier and Confluence consumer now enforce the unresolved method-provenance boundary at runtime, not documentation alone. See [the canonical specification checkpoint](CHART_DRAWING_ANALYSIS_SPECIFICATION.md#runtime-fail-closed-enforcement-for-missing-method-provenance-2026-12-27). Ownership remains unchanged: `domain/analysis/analysis_conflicts.py` owns the pure conservative policy; `domain/analysis/confluence.py` consumes it; the existing reconciliation and Confluence tests remain the test owners. No new schema, registry, module, Port or test owner was added. GAP-ANA-03 remains **OPEN**.


## Specialist producer implementation prerequisite — 2026-12-27

A read-back of the assigned specialist owners confirms that the inspected analytical modules are empty or documentation-only, while `intelligence/analysis_engine.py` has no executable coordinator. `finding.py` is a value model, not an algorithm producer. The sequencing and exact inspected scope are recorded in [the canonical analysis specification](CHART_DRAWING_ANALYSIS_SPECIFICATION.md#method-provenance-implementation-sequencing-gate). No method registry or producer-provenance schema should be introduced before an actual specialist implementation and Finding producer exist. GAP-ANA-01 and GAP-ANA-03 remain **OPEN**.
