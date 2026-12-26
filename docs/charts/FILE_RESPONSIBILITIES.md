# Chart File Responsibility Register

- Project: MetaTrader
- Document version: 0.3.2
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
| contracts/chart_state.py | Platform-neutral boundary data schemas for chart snapshots and state-classification results | Domain invariants/policies, Ports/Protocols, workflow orchestration or concrete adapters |
| contracts/chart_objects.py | Observed/intended drawing-object boundary data with identity, ownership evidence, confidence and provenance | Generic OCR/candle candidates, pixel detection, matching or lifecycle decisions |
| contracts/drawing_plan.py | Drawing-plan boundary contract | Geometry implementation |
| adapters/vision/chart_layout_reader.py | Visual layout observations | Domain layout policy |
| application/chart_state_workflow.py | Compare accepted observation envelopes, classify state changes and evaluate readiness | Capture, Vision extraction, raw-image quality validation or adapter internals |

## Desktop, terminal and platform boundaries

These are architectural ownership decisions for existing paths, not claims that placeholder modules already implement the behaviors.

| File | Exclusive responsibility | Must not own |
|---|---|---|
| adapters/desktop/screen_capture.py | Implement the Windows Desktop visual-frame acquisition capability and attach validated capture metadata | Shared capture policy, OCR, chart interpretation, calibration or persistent storage |
| adapters/desktop/process_controller.py | Implement the bounded `ports/process_port.py` process-start capability for verified Windows Desktop environments, using structured arguments and explicit executable policy | MetaTrader-specific configuration, terminal readiness, window discovery/focus, arbitrary shell/command execution or trading operations |
| adapters/desktop/window_observer.py | Discover desktop windows and observe window identity, focus state and geometry | MT5 chart semantics, terminal readiness policy, drawing decisions |
| adapters/desktop/mouse_controller.py | Execute authorized low-level mouse input and report execution/uncertainty | Coordinate meaning, drawing geometry, tool selection, ownership or verification |
| adapters/desktop/keyboard_controller.py | Execute allowlisted low-level key input with bounded duration and safe key release | Tool selection policy, trading commands, focus policy or market analysis |
| adapters/metatrader/terminal_launcher.py | Resolve terminal-specific launch configuration and request launch through a platform process capability | Direct OS process management in Application, arbitrary shell execution, order execution |
| adapters/metatrader/terminal_session.py | Observe and normalize MetaTrader-specific session state through ports | OS window focus, input execution, final workflow readiness decisions |
| adapters/metatrader/terminal_health.py | Collect terminal health signals and report evidence with freshness/provenance | Owning a second session state machine or deciding chart readiness |
| application/terminal_lifecycle.py | Orchestrate optional launch requests through `ports/process_port.py`, bounded waits, independent readiness evaluation, loss detection and bounded recovery | Direct process/window/input APIs or vendor-specific implementation |
| ports/desktop_port.py | Declare desktop-specific target discovery, window identity, focus and geometry observation capabilities | Shared frame capture contract, platform implementation or MT5-specific policy |
| ports/process_port.py | Declare a narrow, platform-neutral, bounded process-start request/result capability with explicit executable identity, structured arguments, cancellation and unsupported/uncertain outcomes | OS process implementation, terminal-specific configuration, window/focus observation, arbitrary shell strings, generic command execution or trading operations |
| ports/visual_observation_port.py | Declare the shared platform-neutral request/result boundary for bounded visual-frame acquisition across supported platforms | Window enumeration/focus mechanics, pixel-processing algorithms, OS/vendor types or terminal-specific policy |
| ports/terminal_port.py | Declare terminal observation and supported non-trading UI capability contracts | Concrete terminal implementation or trading/order APIs |
| ports/input_port.py | Declare explicit, bounded mouse/keyboard interaction contracts | OS implementation or semantic chart geometry |
| contracts/interaction.py | Define bounded platform-neutral mouse/keyboard commands and dispatch receipts, including partial/unknown/release states | OS calls, chart-object schemas, drawing-plan semantics, image observations or semantic verification |

## Process-launch boundary decision

The process-launch contract is an approved architectural addition, not an implemented capability. The required future files are `ports/process_port.py` and `adapters/desktop/process_controller.py`; do not create empty placeholders. Implement them only with typed request/result contracts, executable allowlisting, structured argument handling, bounded execution, cancellation, explicit unsupported/denied/failed/uncertain states, and contract/adapter tests. The existing `adapters/metatrader/terminal_launcher.py` remains the MetaTrader-specific configuration adapter and delegates process creation; `application/terminal_lifecycle.py` coordinates the workflow. Android process launch is not claimed and requires a separate capability implementation plus real-device verification.

## Vision ownership

| File | Exclusive responsibility | Must not own |
|---|---|---|
| adapters/vision/chart_detector.py | Classify chart presence/type candidates from visual evidence | Outer bounds, inner viewport, OCR or readiness |
| adapters/vision/chart_region_detector.py | Detect outer chart-pane bounds | Chart classification or internal layout |
| adapters/vision/chart_layout_reader.py | Segment internal chart regions | Outer pane bounds, final viewport bounds or axis semantics |
| adapters/vision/chart_viewport_detector.py | Detect drawable plot viewport bounds | Outer chart detection or price/time calibration |
| adapters/vision/chart_text_reader.py | Generic OCR text candidates with pixel bounds and confidence | Semantic interpretation or specialized scale fitting |
| adapters/vision/price_axis_reader.py | Extract visible price labels and pixel positions | Time axis, scale mathematics or transforms |
| adapters/vision/time_axis_reader.py | Extract visible time labels and pixel positions | Price axis, timezone policy or transforms |
| adapters/vision/chart_scale_reader.py | Sole composition owner for price- and time-axis observations from the same frame/region | OCR internals, axis extraction algorithms, scale mathematics or coordinate transforms |
| adapters/vision/scale_observer.py | No independent responsibility; consolidation candidate pending reference audit | A parallel scale/OCR extraction pipeline |
| adapters/vision/coordinate_mapper.py | Map image-local pixels to captured screen pixels | Price/time transforms or input dispatch |
| adapters/vision/candle_detector.py | Detect candle-shaped pixel candidates | OHLC truth, market interpretation or chart-object lifecycle |
| adapters/vision/object_detector.py | Detect non-candle drawing-object pixel candidates | Canonical identity, ownership, matching or mutation |
| adapters/vision/toolbar_detector.py | Detect visible toolbar control candidates | Tool choice, activation or clicking |
| adapters/vision/screenshot_quality.py | Measure raw image suitability and report quality evidence | Chart readiness or drawing authorization |
| application/market_observation.py | Coordinate capture, Vision extraction and acceptance of one observation envelope | Cross-frame state history or readiness classification |

## Approved minimum Vision contract additions

The consumer-boundary audit identified two missing, shared contracts. These are approved architectural additions for the implementation phase; they are not yet materialized as source files. Do not create empty placeholder files. Implement each only with its corresponding typed schema, validation and contract tests.

| Required file | Exclusive responsibility | Owner/consumers | Dependency effect | Acceptance criteria |
|---|---|---|---|---|
| `contracts/visual_frame.py` | Platform-neutral frame identity and capture metadata: frame ID, timezone-aware capture instant, monotonic capture reference/timebase, dimensions, pixel format, color space, orientation/rotation, image origin, crop and explicit mapping metadata between image-local and captured-screen coordinates; opaque display/session references only | Contract owner for frame metadata; consumed by `ports/visual_observation_port.py`, platform capture adapters, Vision adapters and `application/market_observation.py` | The shared Visual Observation Port and platform capture adapters use this contract for request/result data; Application and Vision consume the same frame identity/coordinate metadata. No OS, GUI, Pillow, OpenCV, NumPy or MetaTrader types may leak inward. Pixel-buffer transport/lifetime remains an explicit design gate and must not be guessed in this metadata contract. | Every observation is bound to one immutable frame identity; coordinate spaces and units cannot be confused; capture time and monotonic freshness reference are distinct; crop/rotation/origin are explicit; missing metadata is explicit rather than defaulted; contract tests cover invalid dimensions, timestamps and coordinate metadata. |
| `contracts/vision_observations.py` | Typed, platform-neutral Vision result schemas sharing frame provenance, pixel-coordinate primitives, confidence/uncertainty and explicit partial/unknown states; includes distinct typed records for chart/region/layout/viewport, text and axis-label, candle, drawing-object, toolbar and image-quality observations | Contract owner for Vision outputs; produced by `adapters/vision/*`, accepted/orchestrated by `application/market_observation.py`, then explicitly mapped/validated before Domain use | Depends on `contracts/visual_frame.py`; no dependency from Domain back to Contracts or concrete Vision libraries. No detector-specific files are added initially. | Each result type preserves its actual evidence and frame reference; text remains raw unless separately parsed; candle candidates never imply OHLC truth; drawing candidates never imply identity/ownership; confidence meaning and uncertainty are explicit; partial, clipped, unreadable, unsupported and failed outcomes remain distinguishable; no generic untyped payload substitutes for typed variants. |

Addition control:
- These two files are the minimum justified set. Do not create one contract file per detector unless a later audit proves a genuinely independent external contract and consumer.
- Do not put pixel-buffer implementation, OCR engine objects, NumPy arrays, OpenCV objects, native handles or platform-specific display objects in either contract.
- Do not make `contracts/visual_frame.py` own capture operations; `ports/visual_observation_port.py` owns the shared callable capture boundary and platform-specific capture adapters own capture mechanics. `ports/desktop_port.py` remains limited to desktop window/target observation.
- Do not make `contracts/vision_observations.py` own extraction algorithms, chart readiness, market interpretation, matching or calibration mathematics.
- Before implementation, settle the opaque frame-payload transport/lifetime contract and verify it can serve both Windows and Android without forcing desktop-only assumptions.
- No implementation, runtime capability, test pass or platform support is claimed by approving these architectural additions.

## Approved shared visual-observation port addition

The platform audit confirmed that `ports/desktop_port.py` cannot be the shared capture port: its target discovery, focus and window geometry operations are desktop-specific, while Android has different lifecycle and capture permissions. A single platform-neutral capture boundary is therefore approved; do not create separate duplicate capture Protocols for Windows and Android.

| Required file | Exclusive responsibility | Consumers/implementations | Acceptance criteria |
|---|---|---|---|
| `ports/visual_observation_port.py` | Callable Protocol for requesting a bounded visual frame for an explicitly identified target/session, with deadline, cancellation and explicit supported/unsupported/inaccessible/partial/stale/failed outcomes. It references `contracts/visual_frame.py` and does not define frame metadata itself. | `application/market_observation.py`; implemented by platform-specific capture adapters, including a future Android adapter only after capability and device verification. Windows Desktop may use `adapters/desktop/screen_capture.py`. | Same Application use case can request a frame without importing OS APIs; unsupported capabilities fail explicitly; frame identity and provenance are preserved; operations are bounded/cancellable; payload transport and lifetime are not guessed by this Protocol and remain a separate design gate. |

Boundary changes:
- `ports/desktop_port.py` is narrowed to desktop target/window discovery, focus and geometry observation. It is not the cross-platform frame-capture Protocol.
- `ports/visual_observation_port.py` is the only shared capture callable boundary. Do not create `android_visual_port.py`, `windows_capture_port.py` or one capture Protocol per detector.
- `adapters/desktop/screen_capture.py` implements the Windows-specific capture mechanics behind the shared port; no Android implementation is implied.
- `contracts/visual_frame.py` remains platform-neutral metadata only. An opaque payload lease/reference, buffer ownership, mutability, lifetime, copying and memory limits must be designed and benchmarked before implementation.

## Vision contract boundary and unresolved items

- `contracts/chart_objects.py` is limited to observed/intended drawing-object boundary data. It is not a universal container for every Vision result.
- `candle_detector.py` produces image-derived candle candidates, not authoritative OHLC candles and not drawing-object identities. Do not route these candidates through `contracts/market_data.py` or `contracts/chart_objects.py` merely because those contracts already exist.
- `chart_text_reader.py`, `price_axis_reader.py` and `time_axis_reader.py` produce OCR/axis candidates with pixel positions, confidence and frame provenance. `contracts/analysis.py` is for analysis findings, not raw visual observations.
- The current source files are architectural docstrings only; no executable detector-to-contract-to-workflow call chain or typed consumer implementation was found in the audited files. The approved additions above close the documented schema ownership gap but do not claim a working pipeline.
- `market_observation.py` coordinates and accepts observation envelopes; it must not become the owner of detector-specific schemas.
- `ports/visual_observation_port.py` owns the shared callable frame-acquisition boundary; `contracts/visual_frame.py` owns frame metadata; platform adapters own capture mechanics. `ports/desktop_port.py` owns desktop-only window/target observation.
- `contracts/chart_state.py` is a data-schema boundary only. The Domain chart-state model owns canonical invariants; `chart_state_workflow.py` owns comparison/readiness orchestration; no Protocol or callable operation belongs in the contract module.

## Domain chart verification and registry ownership

| File | Exclusive responsibility | Must not own |
|---|---|---|
| domain/charts/lifecycle/object_detection.py | Validate and normalize structured candidates already produced by Vision | Pixel-level detection or OCR |
| domain/charts/lifecycle/matching.py | Match intended drawings to normalized observed objects | Image detection, ownership policy or mutation |
| domain/charts/lifecycle/drawing_verification.py | Verify one drawing object's semantic and geometric correctness | Chart-wide invariants, screenshot processing or recovery |
| domain/charts/verification/visual_verifier.py | Verify operation-scoped chart-level invariants against before/after snapshots | Per-object geometry verification or ongoing readiness |
| application/chart_state_workflow.py | Classify chart state changes and readiness from accepted observations | Operation-specific before/after verification |
| domain/charts/lifecycle/reconciliation.py | Classify intended-versus-observed lifecycle discrepancies | Re-running matching or orchestrating recovery |
| domain/charts/lifecycle/object_recovery.py | Pure domain decision whether a specific operation is safe to resume | Recovery sequencing or retries |
| application/recovery_workflow.py | Orchestrate recovery decisions using fresh evidence and domain results | Matching algorithms or low-level input cleanup |
| domain/charts/drawing/specifications.py | Canonical schema for each drawing tool and anchor semantics | Catalog registration or runtime platform mapping |
| domain/charts/drawing/drawing_tool_catalog.py | Single canonical catalog composition and lookup | Tool geometry or runtime support claims |
| domain/charts/registry/tool_registry.py | No independent responsibility; consolidation candidate pending reference audit | A second tool registry/catalog or duplicate tool definitions |

## MetaTrader visual-adapter ownership

| File | Exclusive responsibility | Must not own |
|---|---|---|
| adapters/metatrader/analytical_tool_adapter.py | Map canonical Domain tool IDs to verified terminal-build-specific visible UI capability descriptors | Geometry, toolbar detection/selection, dispatch or verification |
| adapters/metatrader/chart_object_adapter.py | Mechanically translate neutral chart-object boundary data to/from the visual adapter representation | Object detection, hidden MT5 object APIs, matching or semantic verification |
| adapters/metatrader/chart_object_reader.py | No independent responsibility; consolidation candidate pending reference audit | A second visual detector or any MT5 object/API/bridge reader |
| adapters/metatrader/chart_object_verifier.py | No independent responsibility; consolidation candidate pending reference audit | A second semantic verifier or acceptance decision |

## Interaction ownership

| File | Exclusive responsibility | Must not own |
|---|---|---|
| interaction/interaction_policy.py | Evaluate whether a proposed visual action is permitted and bounded | OS input execution or market decisions |
| interaction/action_sequence.py | Immutable ordered composition of typed interaction commands and preconditions | Dispatch, drawing-plan semantics, image observation or visual verification |
| interaction/visual_controller.py | Sole owner of serialized input transactions, pre-dispatch checks, dispatch and held-input cleanup | Tool selection, plan compilation, semantic verification, OS implementation or recovery decisions |
| interaction/tool_selector.py | Select a verified MetaTrader drawing tool from an approved capability catalogue | Toolbar clicks, drawing geometry or unsupported tool assumptions |
| interaction/toolbar_navigation.py | Navigate the visible toolbar and report observed selection state | Deciding whether a drawing intent is geometrically valid |
| interaction/chart_navigation.py | Execute bounded visual chart navigation | Deciding analytical zoom/pan policy or interpreting market direction |
| interaction/coordinate_clicks.py | Validate target/frame freshness and create a typed screen-pixel click command | Coordinate transforms, OS calls or command dispatch |
| interaction/mouse_actions.py | Translate interaction-level mouse intents into input-port requests | Direct OS calls or semantic ownership |
| interaction/keyboard_actions.py | Translate interaction-level key intents into input-port requests | Direct OS calls, unrestricted shortcuts or trading commands |
| interaction/drawing_interactor.py | Compile a validated drawing plan into an ordered interaction sequence | Plan validation, capability truth, toolbar detection, input dispatch or semantic verification |
| interaction/action_verification.py | Validate interaction dispatch receipts, command correlation/order and held-input release state only | Screenshot interpretation, chart-object matching or semantic drawing verification |
| interaction/visual_recovery.py | No independent responsibility; consolidation candidate pending reference audit | Recovery state machine, input cleanup already owned by visual_controller, retries or application recovery decisions |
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

- adapters/metatrader/window_focus.py duplicates the platform-level focus responsibility already stated by adapters/desktop/window_observer.py. Do not implement both. Retain the desktop adapter as owner; inspect imports/references before deciding whether the MetaTrader path is deleted or repurposed.
- terminal_health.py and terminal_session.py must not maintain competing lifecycle state. Keep health-signal collection separate from session observation only if independent consumers and contracts justify it; otherwise consolidate.
- interaction/coordinate_clicks.py and adapters/desktop/mouse_controller.py are distinct only if the former owns freshness/frame validation and port dispatch while the latter owns low-level OS input.
- interaction/action_sequence.py, visual_controller.py, drawing_interactor.py and application/drawing_workflow.py must not each orchestrate the entire drawing lifecycle. Their ownership is respectively sequence representation, interaction coordination, drawing-step execution and application workflow orchestration.
- interaction/action_verification.py validates only interaction-dispatch receipts; Domain drawing_verification checks semantic/geometric correctness, and Application drawing_workflow owns the verification lifecycle. Vision only supplies observations.
- No Android adapter files are added in this phase. First define the required platform capability contract and validate actual target-device/MetaTrader constraints.
- adapters/vision/scale_observer.py has no separate extraction responsibility while chart_scale_reader composes price_axis_reader and time_axis_reader; inspect references before removal.
- interaction/visual_recovery.py has no separate recovery responsibility while visual_controller owns input cleanup and application/recovery_workflow owns recovery decisions; inspect references before removal.
- domain/charts/lifecycle/duplicate_detection.py is a consolidation candidate unless a distinct algorithm and independent consumer from matching.py are demonstrated.
- adapters/metatrader/chart_object_reader.py and chart_object_verifier.py have no independent responsibilities while Vision detection and Domain/Application verification already have canonical owners; inspect references before removal.
- domain/charts/registry/tool_registry.py is a consolidation candidate because drawing_tool_catalog.py already owns canonical tool registration and lookup.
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
| application/analysis_workflow.py | Coordinate analysis scope over already accepted observations, including timeframe/context inputs when explicitly supplied | Acquiring frames, changing terminal timeframe UI, hidden market-data access or Domain analysis policy |
| intelligence/analysis_engine.py | Top-level coordination of focused analyses for one accepted market snapshot | Duplicating timeframe analysis, alignment/reconciliation, acquisition or persistence |
| adapters/vision/time_axis_reader.py | Extract visible time/date label candidates, pixel positions, confidence and provenance from a chart frame | Price-axis extraction, timezone interpretation, candle timestamp reconstruction or transforms |
| contracts/market_data.py | Platform-neutral schemas for normalized market observations, units, timeframe, provenance and explicit result states | Domain invariants, data acquisition, analysis formulas or storage schemas |
| ports/market_data_port.py | Application-facing read-only port for a separately approved market-data source | Domain dependency, concrete acquisition, MetaTrader hidden APIs/IPC/bridge or order operations |
| adapters/metatrader/market_data_reader.py | No adapter capability is approved by this register; source and visual-only compatibility review is required before assigning implementation ownership | Any assumed MetaTrader API/MQL5 bridge, terminal memory/IPC or undocumented data path; no implementation claim is implied |
| storage/market_data_repository.py | Persistence/retrieval of approved normalized market-data records and provenance | Data acquisition, freshness policy, temporal interpretation or analysis decisions |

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
| domain/analysis/market_structure.py | Classify validated swing points and structural sequences (including higher/lower highs and lows and structural breaks) | Pixel/candle detection, trend-strength scoring, market-bias conclusions or scenario composition |
| domain/analysis/trend_analysis.py | Assess trend direction, persistence, strength and explicit invalidation from validated structural/price evidence | Swing extraction, momentum measurement, market-bias aggregation or trade execution |
| domain/analysis/market_bias.py | Classify directional market bias from independently produced trend, structure and context findings | Recomputing source analyses, resolving evidence conflicts or issuing orders |
| domain/analysis/momentum.py | Measure and classify momentum from normalized price/volume series with explicit lookback and units | Trend/market-bias ownership, volatility regime classification or signal execution |
| domain/analysis/volatility.py | Measure realized/range volatility and volatility expansion/contraction from validated series | Market-regime policy, risk sizing, stop placement or market-data acquisition |
| domain/analysis/price_action.py | Classify local candle/price-behavior formations and sequences from normalized OHLC observations | Pixel candle detection, multi-swing chart formations or named chart-pattern catalog ownership |
| domain/analysis/chart_patterns.py | Classify multi-swing chart formations from validated structural pivots and price geometry | Pixel detection, raw candle extraction or generic price-action classification |
| domain/analysis/support_resistance.py | Derive and represent support/resistance levels or zones from validated price/structure evidence, including strength and invalidation evidence | Supply/demand methodology, liquidity-sweep classification or drawing execution |
| domain/analysis/supply_demand.py | Derive supply/demand zones using explicit displacement/base/mitigation evidence and preserve source provenance | Generic support/resistance policy, liquidity pools/sweeps or chart drawing |
| domain/analysis/liquidity.py | Identify liquidity pools, equal-high/low clusters and sweep/reclaim evidence from validated price structure | Generic support/resistance zoning, hidden order-book claims or broker data acquisition |
| domain/analysis/entry_exit_levels.py | Calculate candidate analytical entry/exit price levels from explicit scenario/rule inputs with instrument tick semantics | Scenario lifecycle/composition, user authorization, risk approval or order placement |
| domain/analysis/analysis_conflicts.py | Classify contradictions and incompatible claims among analysis findings while preserving both sources and uncertainty | Selecting a winning timeframe, recomputing findings or silently discarding conflicts |
| domain/analysis/confluence.py | Aggregate independent, mutually compatible supporting findings and expose evidence coverage/strength | Conflict resolution, duplicate counting, final scenario lifecycle or trading decisions |
| domain/analysis/scenario.py | Compose a reviewable market scenario from existing findings, candidate levels, trigger conditions and invalidation criteria | Recomputing entry/exit levels, generating source findings, risk authorization or execution |
| intelligence/decision_engine.py | Coordinate approved analysis outputs into a traceable, human-reviewable conclusion while preserving conflicts, uncertainty and missing evidence | Domain calculations, acquisition, autonomous trading decisions, order submission or modification |

Boundary clarifications:
- `market_structure.py` extracts structural relationships from validated pivots; `trend_analysis.py` assesses trend behavior; `market_bias.py` classifies directional context from those findings. These must not become three competing trend engines.
- `price_action.py` concerns local OHLC behavior; `chart_patterns.py` concerns multi-swing geometric formations. Both consume validated market data, never screenshot pixels.
- `support_resistance.py`, `supply_demand.py` and `liquidity.py` represent distinct analytical concepts. Their outputs may overlap spatially but must retain method, evidence and provenance; do not merge them into one generic "levels" result.
- `confluence.py` combines compatible evidence; `analysis_conflicts.py` classifies contradictions. Confluence must not hide a conflict or count correlated evidence as independent.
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
| domain/instruments/trading_session.py | Instrument-specific session schedule definitions and exceptions supplied as validated calendar data | Clock access, calendar acquisition, generic temporal primitives or freshness classification |
| contracts/instruments.py | Platform-neutral boundary schemas for instrument specifications, broker constraints, source/provenance and explicit unknown/unavailable states | Domain invariants, broker SDK types, acquisition or storage schemas |
| ports/broker_metadata_port.py | Read-only Application capability contract for approved instrument/broker metadata with provenance, freshness and unavailable states | Broker login/session management, account context, orders, hidden MT5 APIs/IPC or Domain policy |
| domain/market_data/quote.py | One timestamped bid/ask quote observation with instrument, units and source provenance | Tick-stream aggregation, spread policy, acquisition or analysis |
| domain/market_data/tick.py | One ordered market tick observation with explicit event time, sequence/provenance and available price/volume fields | Quote aggregation, series storage or broker connectivity |
| domain/market_data/spread.py | Pure spread semantics and derivation from compatible bid/ask values with explicit price/tick units | Quote acquisition, instrument specification ownership or risk policy |
| domain/market_data/volume.py | Market-volume value semantics and explicit distinction between tick volume and real/traded volume where supplied | Volume acquisition, liquidity interpretation or assuming unavailable volume is zero |
| domain/market_data/price_series.py | Ordered, instrument/timeframe-consistent series of validated price observations with continuity/provenance references | Data acquisition, analytical indicators or persistence |
| domain/market_data/data_integrity.py | Cross-record integrity checks such as ordering, duplicate sequence/timestamps, impossible transitions and structural gaps | Freshness thresholds, market-session calendars or completeness scoring |
| domain/market_data/quality.py | Completeness and value-validity assessment for a supplied market-data batch, preserving missing/invalid evidence | Freshness/age classification (owned by data_freshness.py), acquisition or repairing/synthesizing missing values |
| domain/market_state/market_regime.py | Canonical regime vocabulary and invariants for a classified market regime | Computing source indicators, data acquisition or trading decisions |
| domain/market_state/market_snapshot.py | Consistent point-in-time aggregate of validated instrument, price, timeframe and analysis-state facts with shared provenance | Acquiring data, recomputing analytical findings or persistence |

Boundary clarifications:
- `symbol_specification.py` owns instrument-intrinsic precision and tick semantics; `broker_constraints.py` owns broker/source-specific restrictions. A broker constraint must never overwrite canonical instrument facts.
- `instrument_constraints.py` remains unassigned pending a consumer/algorithm audit. Do not implement it as a duplicate of `symbol_specification.py` or `broker_constraints.py`; add a separate responsibility only if a distinct rule set and independent consumer are proven.
- `trading_session.py` describes instrument-specific session schedules; `domain/market_data/market_session.py` evaluates membership in supplied session/calendar intervals; neither owns a wall clock or external calendar acquisition.
- `quote.py`, `tick.py`, `spread.py` and `volume.py` are distinct value semantics, not separate acquisition pipelines. `price_series.py` composes validated ordered records; it does not duplicate their invariants.
- `data_integrity.py` checks structural consistency across records; `quality.py` assesses completeness/value validity; `data_freshness.py` alone classifies age against explicit thresholds.
- `market_regime.py` defines the regime model/vocabulary; `market_snapshot.py` assembles a coherent point-in-time state. Neither performs acquisition or owns indicator formulas.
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
| observability/evidence_recorder.py | Record and correlate references to screenshots, observations, UI actions and verification outcomes | Evidence requirement orchestration, screenshot capture mechanics or repository implementation |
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
- `action_guard.py` evaluates whether a specifically requested consequential visual action has the required human authorization and preconditions. `interaction/interaction_policy.py` separately enforces the technical allowlist and bounds of commands. Neither dispatches input.
- `manual_trading_policy.py` is the canonical manual-only rule. `manual_execution_boundary.py` remains unassigned pending a reference/consumer audit; do not duplicate the manual-only policy or invent a second order-blocking subsystem.
- `entry_exit_validation.py`, `risk_reward.py`, `stop_loss.py` and `take_profit.py` own narrow deterministic checks/calculations. `risk_validation.py` composes their results; it must not copy their formulas. All values are informational and for human review, not a recommendation to place an order.
- `scenario_validation.py` checks structural consistency of a composed scenario; `safety/risk_validation.py` checks numerical risk/level consistency. Neither owns the scenario model or source analysis.
- `application/evidence_workflow.py` decides when evidence is required and correlates it; `observability/evidence_recorder.py` records event/evidence references; `storage/evidence_repository.py` persists manifests; `storage/screenshot_repository.py` persists raw screenshot artifacts. These are separate only while these distinct consumers and data lifecycles remain.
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
| domain/charts/drawing/trendlines.py | Two-anchor infinite/bounded line equation and explicit extension policy | Trend interpretation, pivot detection or market signals |
| domain/charts/drawing/vertical_lines.py | Timestamp-aligned vertical marker geometry with explicit price extent | Event/session interpretation or time-axis extraction |
| domain/charts/geometry/coordinates.py | Immutable typed coordinate/anchor values with explicit space, axis, origin and units | Coordinate conversion, calibration fitting or viewport discovery |
| domain/charts/geometry/viewport.py | Immutable visible chart viewport bounds, price/time ranges and viewport identity/version | Screenshot boundary detection, zoom/pan commands or coordinate conversion |
| domain/charts/geometry/calibration.py | Pure calibration solution/fit from already validated anchor correspondences, tied to chart-state identity/version | Anchor discovery, quality thresholds, applying transforms or recalibration workflow |
| domain/charts/lifecycle/object_lifecycle.py | Pure chart-object lifecycle state vocabulary and legal transition invariants | Workflow sequencing, input, persistence or retries |
| domain/charts/lifecycle/object_update.py | Pure eligibility and invariant validation for a proposed update to an identified drawing object | Locating/selecting objects, dispatch, applying updates or post-action verification |
| domain/charts/lifecycle/object_deletion.py | Pure deletion eligibility decision from ownership, protection, identity certainty and scoped intent | Finding/clicking objects, user-confirmation workflow or claiming deletion occurred |
| domain/charts/registry/object_registry.py | In-memory domain identity/index semantics and deterministic metadata lookup for chart objects | Durable persistence, visual discovery, matching or mutation |
| contracts/analysis.py | Typed boundary schemas for analysis requests/findings, provenance, confidence and explicit partial/conflict states | Analysis formulas, alignment policy or workflow orchestration |
| ports/repository_port.py | Narrow source-neutral persistence Protocols and typed outcomes for approved aggregate records | Database/ORM/filesystem implementation, business rules or universal CRUD |
| storage/observation_repository.py | Persist and retrieve structured observation envelopes and their frame/screenshot references | Raw screenshot binary storage, Vision extraction or observation acceptance |

Boundary clarifications:
- `coordinates.py` defines coordinate values; `viewport.py` defines the visible chart domain; `calibration.py` solves mapping parameters; `calibration_quality.py` judges solution quality; `transform.py` applies an accepted transform. These are separate mathematical responsibilities.
- `object_lifecycle.py` owns valid state transitions; Application workflows own sequencing; `object_update.py` and `object_deletion.py` are pure eligibility policies; adapters only dispatch approved visual operations.
- `object_registry.py` is a deterministic domain index, not durable storage. Repositories remain the persistence source of truth.
- `duplicate_detection.py` remains a consolidation candidate: retain it only if its duplicate-grouping algorithm and independent consumer are proven distinct from `matching.py`.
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


## Unresolved responsibility and consolidation queue

The following existing files remain intentionally unassigned. They are not included in the assigned-file count. No source file may be implemented, deleted, or merged until its source boundary, consumers, references and acceptance evidence are established.

| Existing file | Current evidence | Required decision gate |
|---|---|---|
| adapters/broker/account_context_reader.py | Empty module; account-context acquisition is not an approved visual-only capability | Keep out of scope unless the user explicitly changes the manual-only/visual-only boundary and approves a lawful read-only source |
| adapters/broker/broker_connection.py | Empty module; no broker connection capability is approved | Do not implement broker login/session connectivity or any order-capable SDK |
| adapters/broker/connection_monitor.py | Empty module; no approved broker connection to monitor | Reconsider only if a distinct, approved read-only metadata source exists; must not duplicate terminal lifecycle/health |
| adapters/broker/broker_profile_reader.py | Docstring only; source and meaning of “broker profile” are unspecified | Determine whether this is user-supplied configuration, visible terminal UI evidence, or an external source; do not infer a broker API |
| adapters/broker/instrument_specification_reader.py | Empty module; overlaps the broker metadata Port and MetaTrader symbol metadata candidate | Prove a distinct approved source and consumer; otherwise consolidate with the canonical metadata adapter |
| adapters/broker/market_session_reader.py | Empty module; overlaps trading-hours reader and Domain market-session semantics | Establish one approved calendar source and one acquisition owner; Domain remains the semantic owner |
| adapters/broker/symbol_rules_reader.py | Docstring only; broker-specific rules source is not approved | Implement only as a translator for explicitly supplied/approved metadata; no SDK, hidden MT5 API or terminal IPC |
| adapters/broker/trading_hours_reader.py | Empty module; overlaps market-session reader | Prove a distinct data contract/source; otherwise consolidate with market_session_reader |
| adapters/metatrader/market_watch_reader.py | Empty module; possible visible Market Watch panel observation, but no dedicated panel-region/result contract is proven | Determine whether visible panel observations add independent value beyond generic Vision/OCR; never use hidden terminal data |
| adapters/metatrader/symbol_metadata_reader.py | Docstring only; read-only symbol/terminal specification observation is underspecified | Restrict to explicitly visible UI evidence or approved user configuration; prove a distinct consumer from generic Vision and broker metadata |
| adapters/metatrader/window_focus.py | Empty module; duplicates desktop/window_observer.py ownership | Reference/import audit before removal or repurposing; desktop/window_observer remains the canonical owner |
| domain/charts/lifecycle/duplicate_detection.py | Pure duplicate grouping is described, but no independent consumer is established | Retain only if algorithm and consumer are demonstrably distinct from matching.py; otherwise merge logic into matching.py |
| domain/instruments/instrument_constraints.py | Empty module; overlaps symbol_specification.py and broker_constraints.py | Identify a separate instrument-intrinsic rule family and independent consumer; otherwise do not implement a third constraints owner |
| safety/manual_execution_boundary.py | Empty module; overlaps manual_trading_policy.py and interaction_policy.py | Determine whether it is a distinct static architecture/port enforcement boundary; do not duplicate the manual-only policy or technical command allowlist |

Audit findings:
- The inspected broker adapter files are empty or docstring-only. No approved broker connection, account-context, external feed or hidden terminal-data capability is established.
- The visual-only rule requires visible UI evidence for MetaTrader observations. A module under adapters/metatrader does not gain permission to use MetaTrader Python APIs, MQL5/EA bridges, terminal memory or undocumented IPC.
- `interaction_policy.py` already owns technical allowlisting/bounds for non-trading visual commands; `manual_trading_policy.py` states the manual-only invariant; Application owns user authorization. A separate manual-execution file needs a distinct enforceable consumer to justify itself.
- These 14 files are the remaining unresolved responsibility queue at this audit stage. The three approved additions (`visual_observation_port.py`, `visual_frame.py`, `vision_observations.py`) are future files and are not part of the current source inventory.

## Header policy

Python modules carry concise metadata, responsibility, forbidden duties, dependency boundary and acceptance intent. Project version is centrally managed; do not duplicate mutable version numbers across unrelated configuration files.
