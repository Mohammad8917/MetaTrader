# Chart, Drawing and Analysis — Detailed Specification Gap Register

- Project: MetaTrader
- Document version: 1.5.20
- Status: Controlled register of unresolved capability-level specifications; not an implementation or acceptance claim
- Repository: https://github.com/Mohammad8917/MetaTrader

## 1. Authority and non-duplication rules

This document records only details that are not yet sufficiently specified by the existing architecture and responsibility records. It is the single collection point for unresolved chart, drawing, perception and analysis specification work.

The authority split is:

- [Chart Architecture](ARCHITECTURE.md): layer boundaries, dependency direction, platform boundaries and system-level lifecycle.
- [File Responsibility Register](FILE_RESPONSIBILITIES.md): exclusive file/test ownership, canonical responsibility boundaries, existing inventories and implementation-status observations.
- This register: unresolved method-, geometry-, capability- and evidence-level details that must be settled before the corresponding implementation is accepted.

Do not copy ownership tables, layer definitions, workflow descriptions, safety rules, generic acceptance principles or existing geometry/analysis responsibilities into this document. Those remain governed by the two documents above. Where a requirement is already sufficiently defined there, link to it and do not restate it.

No new source, Contract, Port or test file is authorized by listing a gap here. Resolve each gap using its already assigned owner and existing test owner unless a separate evidence-based architecture decision proves that no existing owner can hold it.

## 2. Critical product requirements — non-negotiable

The following three capability groups are critical acceptance requirements, not optional enhancements. Their specification, implementation and verification must be tracked separately. None may be declared complete because an owner file, Docstring, catalogue entry, screenshot mock-up or unexecuted test exists.

### CRITICAL-CHART-01 — Comprehensive chart analysis

The system must produce a traceable, bounded and uncertainty-aware analysis of the available chart evidence. The required analytical coverage includes market structure and swing points; trend direction/strength/continuation/reversal; market bias; momentum; volatility and compression/expansion; price action; chart patterns; support/resistance levels and zones; supply/demand zones; liquidity-related visible structures and sweep/reclaim hypotheses; confluence with correlation controls; multi-timeframe alignment/reconciliation; scenario conditions and invalidation. Each method must have a selected/versioned variant, exact formula or predicates, inputs/units, parameters, minimum data/sample requirements, confirmation timing, missing/partial/stale-data behavior, known limitations and reference vectors. The system must preserve conflicting and insufficient evidence and abstain rather than manufacture certainty. It must not infer unavailable OHLC, hidden market state, ownership or future direction from visual resemblance alone.

### CRITICAL-CHART-02 — Market-condition-aware method and tool selection

The system must classify market context as a multi-dimensional, time-bounded state rather than a single simplistic label. At minimum, the specification must cover trend state, range/balance state, volatility level and transition (including compression/expansion), structural state (continuation, breakout, retest, reversal candidate or unclear), data quality/freshness and uncertainty. It must define the inputs, confirmation delay, thresholds and their validation basis, hysteresis/transition handling, stale-state invalidation and abstention behavior. A decision policy must map validated context plus a specific analytical finding to eligible methods and, separately, eligible visual drawing tools. The policy must consider evidence quality, timeframe, geometry suitability, tool availability for the exact supported client/build, and the risk of misleading annotation. It must explicitly define when no method/tool is selected. Tool selection is not permission to trade or to execute an order.

### CRITICAL-CHART-03 — Geometrically accurate drawing and independent verification

Every annotation must be traceable to its analytical finding and source evidence. Its specification must define the exact canonical tool, anchor count/roles/order, time-price or pixel coordinate semantics, geometry construction, extension/clipping behavior, price precision/tick quantization, tolerances, style/properties, timeframe visibility and invalidation/update policy. The visual execution path must use only approved visible UI interaction. Before drawing, calibration and target-chart state must be valid; after drawing, an independent observation must verify tool identity/type, anchor positions, geometry, properties and intended chart/timeframe. Verification tolerances must be empirically justified per tool and client/build. Failed, ambiguous or unverifiable drawing must remain explicitly unverified and must not be reported as successful.

These critical requirements are binding across all gaps in this register. A requirement is **document-complete** only when its method/policy and measurable acceptance criteria are fully specified and mapped to existing owners. It is **implementation-complete** only when code and tests exist. It is **VERIFIED** only when reproducible test and applicable real-client/build evidence pass independently. No percentage or status may collapse these three evidence levels into one.

## 3. Gap status vocabulary

- **OPEN** — required detail has not been specified or evidence is absent.
- **IN REVIEW** — candidate detail/evidence exists but has not passed independent review.
- **SPECIFIED** — exact semantics and acceptance criteria are documented; implementation is not implied.
- **VERIFIED** — executable and, where applicable, real-platform evidence passes for a named scope.
- **NOT APPLICABLE** — explicitly justified for a named tool/platform/build; omission is not allowed.

A gap may not be marked SPECIFIED from a file name, short Docstring, catalogue entry or general prose statement. VERIFIED requires reproducible evidence tied to a commit, environment, tool/client build and test or fixture version.

## 4. Consolidated unresolved specification register

| ID | Area | Existing canonical owner(s) | Missing detail to resolve | Required closure evidence | Status |
|---|---|---|---|---|---|
| GAP-VIS-01 | Frame payload and observation boundary | `contracts/visual_frame.py` (approved future), `ports/visual_observation_port.py` (approved future), capture adapters, `application/market_observation.py` | Define payload representation/ownership, immutable snapshot semantics, pixel-layout metadata, lifetime, cancellation/partial failure and per-platform dimension/stride/byte/concurrency budgets. The current `screen_capture.py` is Docstring-only; no real capture behavior is established. | Reviewed payload decision; named-platform resource profile; executable immutability/layout/cancellation/failure/concurrency tests; actual Windows capture-adapter evidence and real captured frames; separate Android decision/evidence before any Android claim. | IN REVIEW |
| GAP-VIS-02 | Visual detector quality and confidence | Existing `adapters/vision/*` owners; `contracts/vision_observations.py` (approved future); `application/market_observation.py` | Define confidence semantics separately per observation family/field, including whether scores are ranking-only or calibrated probabilities, candidate preservation, detector disagreement, abstention and operating-envelope boundaries. No labelled visual frame corpus is present in the reviewed test tree; visual confidence cannot be assumed calibrated. | Versioned labelled real-frame fixtures separated by chart/session/time to prevent leakage; per-detector/field metrics; calibration/reliability evidence where probabilistic meaning is claimed; false-positive/negative and abstention analysis; drift/limitations record; thresholds derived from held-out data. | OPEN |
| GAP-VIS-03 | Chart evidence extraction completeness | Existing chart/candle/axis/layout/text/volume Vision owners and observation contracts | Define complete field inventory and epistemic class (directly legible observation, geometry-derived estimate or downstream hypothesis), provenance, coordinate space, uncertainty, visibility/completeness, cross-detector conflict, alternatives and unsupported modes. Define corpus governance and prevent frame/chart/session leakage. At baseline, `tests/fixtures/` contains only empty `__init__.py` and zero-byte `market_data_fixtures.py`; no visual frame/image assets or labelled visual corpus exist in the tree. | Versioned real-frame corpus with annotation protocol/adjudication and inter-annotator agreement; disjoint leakage-controlled splits; per-field metrics/error bounds by build/theme/DPI/zoom/scroll/layout; clipping/occlusion/partial-candle/conflict fixtures; provenance and abstention tests; independent held-out report. Synthetic or mock-only frames cannot establish real-client visual capability. | IN REVIEW |
| GAP-GEO-01 | Price/time calibration model | `domain/charts/geometry/scale.py`, `calibration.py`, `calibration_quality.py`, `transform.py`; Vision axis readers | Specify separate price and horizontal-time mappings, supported scale models, anchor admissibility/sufficiency, fitting/outlier policy, residual/coverage/uncertainty, coordinate-space composition, tick precision, out-of-domain behavior and invalidation. Define empirical per-axis error budgets. Existing `test_chart_geometry.py` is Docstring-only and `test_visual_chart_calibration.py` is empty; neither supplies executable or real-frame proof. | Reviewed mathematical model; deterministic anchor/reference fixtures; round-trip/property and degenerate-case tests; measured per-axis error distributions and maximum-error bounds on named terminal configurations; session-gap, reversed/log-scale, resize/DPI/zoom/scroll and stale-calibration rejection evidence from real captured frames. | IN REVIEW |
| GAP-DRAW-01 | Per-build, per-operation drawing capability | `contracts/drawing_capabilities.py` (approved future), `adapters/metatrader/analytical_tool_adapter.py`, `interaction/tool_selector.py`; source evidence from Vision/Interaction owners | Define one row per stable canonical tool ID × exact platform/client edition/build × UI/chart mode × operation (`create`, `select`, `edit`, `delete`). Reconcile IDs from existing specifications/catalog; family filenames and vendor labels are not IDs. The capability Contract is not yet present as executable code. | Complete canonical-ID enumeration with no missing/duplicate mappings; exact profile/operation evidence; independent read-back per operation; explicit preconditions and negative evidence; tests for default-UNVERIFIED and fail-closed behavior; no missing row defaults to support. | IN REVIEW |
| GAP-DRAW-02 | Tool geometry and static drawing properties | Existing family owners under `domain/charts/drawing/*`, canonical `specifications.py` and catalogue | For every canonical tool ID define anchor count/role/order, coordinate semantics, construction/extension/clipping/degeneracy, tick quantization, static properties/defaults and geometric snapping. Each ID maps to one specification and one geometry owner. Existing `test_chart_tool_catalog.py` and `test_tool_registry.py` are empty; `test_chart_geometry.py` is Docstring-only, so there is no executable per-tool geometry/catalog proof. | Reconciled canonical inventory; one reviewed geometry/property record and an explicit test-owner mapping per ID; deterministic reference/property/boundary tests; no duplicated formulas; explicit unsupported/not-applicable decisions. | OPEN |
| GAP-DRAW-03 | Visual tool-interaction sequencing | `interaction/toolbar_navigation.py`, `drawing_interactor.py`, `action_sequence.py`, `visual_controller.py`, input Port and platform input adapters | Specify UI mechanics only: toolbar activation, ordered pointer/key actions, modifier timing, completion/cancel, focus/modal failures, deadlines and held-input release. `test_visual_interaction.py` is Docstring-only; no executable sequence/dispatch test or real interaction trace is present. | Per-build traces/fixtures; deterministic tests for order, modifier timing, cancellation, focus loss, partial dispatch and release; receipt tests; independent chart observation as a separate verification step. | OPEN |
| GAP-DRAW-04 | Market-aware semantic drawing-tool choice | `domain/charts/drawing/planning.py` (sole semantic choice owner), existing regime/finding inputs, canonical `specifications.py` and catalog; runtime availability supplied separately by DRAW-01 | Define versioned decision matrix mapping validated regime/context plus finding type/status/evidence quality/timeframe to eligible canonical IDs, ranking/tie-breaks, exclusions, prerequisites, no-draw and abstention. `test_tool_selection.py` is empty; no behavioral selection proof exists. | Complete matrix over approved context/finding/tool families; deterministic positive/negative/ambiguous/tie/no-draw tests; stale/conflicting/insufficient evidence tests; prove no unverified tool is substituted after semantic choice. | OPEN |
| GAP-LIFE-01 | Object identity, matching, ownership and lifecycle safety | Existing Domain owners `object_detection.py`, `duplicate_detection.py`, `matching.py`, `ownership.py`, `object_lifecycle.py`, `object_update.py`, `object_deletion.py`, `reconciliation.py` and `drawing_verification.py` | Specify normalization/identity, duplicate grouping, matching cost/tolerances, ambiguity, ownership proof, legal lifecycle transitions and property-specific verification. Current `test_drawing_verification.py` is empty; `test_drawing_lifecycle.py` and `test_drawing_duplicates.py` are Docstring-only. | Labelled object fixtures; deterministic positive/negative/ambiguous tests; justified tolerances; executable tests proving unknown/user-owned objects cannot be mutated/deleted and ambiguous matches cannot authorize destructive actions; real-client independent read-back. | OPEN |
| GAP-ANA-01 | Specialist analysis methods | Existing owners in `domain/analysis/*` listed under Domain analysis ownership in the Register | For each specialist select/version the exact method variant; define predicates, inputs/units, parameters/lookbacks, minimum sample/continuity, warm-up, boundary/equality, missing/partial/stale behavior, invalidation, outputs and limitations. Separate method-local intermediates from reusable measures. No dedicated test path is currently listed for several specialists (including chart patterns, confluence, entry/exit levels, liquidity, market bias/structure, momentum, price action, supply/demand, trend and volatility); shared coverage must be explicitly mapped, not assumed. | Method record tied to owner; one-owner formula crosswalk with ANA-02; one explicit test-owner mapping per method; hand-calculated vectors and positive/negative/boundary/missing/stale/conflicting tests; deterministic numerical/property tests; independent review of assumptions and duplicate formulas. | OPEN |
| GAP-ANA-02 | Indicator/derived-measure scope | Existing specialist analysis owners in `domain/analysis/*`; `contracts/analysis.py` for boundary findings | Maintain a bounded specification inventory of genuinely reusable indicators/derived measures, distinguishing them from method-local intermediates. For each measure record stable identity/version, exact formula/source, input series, parameters, units, warm-up/smoothing, numerical stability, missing-value policy and exactly one existing formula owner. Consumers reference the owner/output; no duplicate formula or second runtime registry is permitted. | Approved bounded inventory mapped one-to-one to formula owners; independent reference vectors and deterministic numerical tests; documented exclusions for method-local intermediates; versioning and duplicate-formula review. | OPEN |
| GAP-ANA-03 | Finding confidence, evidence lineage/dependence and abstention calibration | Each specialist owns confidence semantics/calibration for its own finding family; domain/analysis/finding.py owns the canonical internal Domain finding/provenance value model; domain/analysis/confluence.py is the sole owner of pairwise lineage-dependence classification and independent-contribution eligibility; contracts/analysis.py carries neutral boundary DTOs only; application/analysis_workflow.py is the sole loss-preserving finding Contract-to-Domain and pairwise-result Domain-to-Contract mapper; intelligence/analysis_engine.py orchestrates only; tests/unit/test_analysis_finding.py, tests/unit/test_analysis_workflow.py (16 executable finding/pairwise/freshness mapping tests) and tests/unit/test_confluence.py are separate Domain-model, Application-mapping and pure-policy test owners | Specify immutable finding/revision and source/series/measure/method identities; explicit instrument/timeframe identity and revision scope; complete event/observation/ingestion temporal provenance, optional reference interval and source-local DST fold evidence; provenance completeness; pairwise symmetric but non-transitive dependency outcomes; reason codes; confidence-family semantics; conservative source/derivation/interval/common-cause rules; stale/conflict/unsupported handling; and exact finding DTO-to-Domain plus pairwise assessment Domain-to-Contract mapping boundaries. The Domain finding model must reuse canonical Domain price-series identities and temporal semantics without importing Contracts, and must reject input-series scope mismatches. Preserve VIS, ANA and REGIME uncertainty as separate semantics. No raw confidence aggregation or inferred statistical independence. | Executable Domain finding-model scope/provenance tests; loss-preserving DTO-to-Domain mapping tests for every identity/revision, provenance role/fold, interval boundary and invalid-invariant path; pairwise and non-transitivity tests; source-record/measure/parent/series overlap vectors; adjacent/unrelated-series interval cases; incomplete/stale/conflicted/unsupported cases; stable reason-code and policy-version traceability; contradiction preservation; no confidence transfer/aggregation; leakage-controlled labelled validation, per-family calibration/reliability and false-positive/negative trade-offs. | OPEN |
| GAP-TEMP-01 | Canonical temporal primitives and interval semantics | `domain/market_data/temporal.py` (sole semantic owner); `contracts/analysis.py` and `contracts/market_data.py` carry neutral timestamp/interval data only; `tests/unit/test_temporal.py` is the existing pure-domain test owner with 21 executable tests | The existing temporal.py now provides executable timezone-aware instant/interval semantics, offset normalization, explicit ZoneInfo fold handling, naive/DST-ambiguous/nonexistent-time rejection, strict interval ordering, half-open boundaries and caller-supplied reference instants. The existing market_data.py and analysis.py Contracts now carry neutral timestamp, source-clock/timezone, series, source-record, finding and lineage references; they do not implement temporal or analytical policy. Keep clock access, freshness thresholds, market calendars, candle invariants and cross-timeframe alignment outside this owner. | Implementation and 21 deterministic temporal/provenance tests exist. Neutral Contract timestamp/interval/provenance fields and contract-shape tests also exist. Closure still requires independent code review, consumer-boundary verification, source clock/timezone provenance validation (including timezone database provenance), and any additional edge cases identified by review. No system-clock reads or I/O; no duplicate temporal Contract. | OPEN |
| GAP-ANA-04 | Multi-timeframe method parameters | `multi_timeframe.py`, `multi_timeframe_alignment.py`, `timeframe_reconciliation.py`, `intelligence/timeframe_analyzer.py` | Exact alignment window/candle-closure rules, partial/missing intervals, freshness, aggregation completeness and agreement/divergence boundaries. Existing `test_multitimeframe_alignment.py` is empty; `test_analysis_reconciliation.py` is Docstring-only. | Deterministic executable fixtures for asynchronous/missing/partial windows, daylight-saving and boundaries; tests proving no implicit timeframe winner or hidden data acquisition. | OPEN |
| GAP-ANA-05 | Market-condition/regime classification | `domain/market_state/market_regime.py` (sole final classifier), specialist owners in `domain/analysis/*` (source findings only), `market_snapshot.py` (aggregation only), `intelligence/analysis_engine.py` (coordination only) | Specify multi-dimensional, time-bounded regime from validated findings: trend, structural range/balance, volatility, structural phase/transition, data quality/freshness and uncertainty. `market_structure.py` supplies range/balance, breakout and retest evidence; `trend_analysis.py` supplies trend invalidation; reversal candidate is a composite provisional hypothesis. No dedicated `test_market_regime.py` or equivalent executable regime test is currently present. | Hand-calculated cases; explicit range/balance, breakout, failed-breakout, retest, trend-invalidation and reversal-candidate fixtures; executable transition/noisy-boundary/stale/missing/ambiguous tests; time-separated validation; per-state confusion/error and calibration; leakage controls. | OPEN |
| GAP-ANA-06 | Analytical method coverage, eligibility and orchestration | Existing specialist owners in `domain/analysis/*`, analysis contracts and `intelligence/analysis_engine.py` | Define required analysis coverage, evidence/timeframe eligibility, dependencies/order, partial results, duplicate/correlated evidence, lineage and abstention/not-applicable conditions. The current test register does not yet provide a complete specialist-to-test-owner crosswalk; a named test file or Docstring is not evidence of executable coverage. | Coverage matrix mapped to one existing specialist owner and one explicit test owner per method; executable reference/negative/boundary/correlation/conflict/partial-evidence tests; end-to-end traceability; independent omission/overlap review. | OPEN |
| GAP-INT-01 | Analysis-to-annotation mapping | Existing `application/analysis_workflow.py`, `application/drawing_workflow.py`, drawing planner and annotation policy owner if already present | Exact eligibility mapping from each finding type/status to optional drawing intent; anchor derivation; label/disclaimer; stale/invalidated handling; human confirmation. `test_observe_analyze_draw_verify.py` is zero-byte, so no end-to-end analysis-to-drawing proof exists. | Mapping table and executable tests for confirmed/provisional/conflicting/stale/insufficient findings; traceability from finding to drawing and source evidence; tests that updates do not silently mutate existing drawings. | OPEN |
| GAP-ACC-01 | Capability-level acceptance evidence | Existing test owners in the Register; no new test paths implied | For every gap define exact fixture/test-vector version, commands, environment, target build, expected result and evidence. Current `test_no_automated_order_execution.py` and `test_no_mt5_api_bridge.py` are empty; `test_manual_trading_boundary.py` is Docstring-only. The six architecture AST checks are not runtime safety proof. | Reproducible evidence indexed by requirement, commit and tree; independent read-back; real-platform evidence per claimed build; executable negative tests proving no order submit/modify/close surface and no hidden MT5 API/MQL5/IPC/data channel; explicit unsupported status where evidence is absent. | OPEN |

### GAP-VIS-01 — Proposed payload contract (IN REVIEW)

The architectural representation decision is fixed: the existing future `contracts/visual_frame.py` carries one immutable `bytes` snapshot with frame metadata. This gap remains IN REVIEW because the concrete pixel-layout vocabulary, named-platform resource ceilings, cancellation/failure evidence and real capture-adapter behavior are not yet independently validated. No additional Contract, Port or capture path is approved.

**Boundary and representation**

- Keep frame identity, capture timestamps/timebase, target association, dimensions, pixel format, color space, orientation, row stride, crop and image-local-to-screen mapping in the existing future `contracts/visual_frame.py` boundary. The shared `ports/visual_observation_port.py` remains the only frame-acquisition Protocol.
- Use one self-contained immutable `bytes` snapshot as the payload representation. The capture adapter owns creation of the snapshot; after publication, no producer may mutate or reuse its storage. Consumers retain an ordinary reference for the duration of their work; normal object lifetime releases it. No borrowed-buffer lease/release protocol is part of the approved design.
- Do not expose `memoryview` over mutable/reusable capture storage, native window handles, OS buffers, Pillow images, NumPy arrays, OpenCV matrices, GPU resources or other library/platform objects through Contracts or Ports.
- A single bounded copy at the adapter boundary is acceptable if required to establish immutable ownership. Repeated or unbounded copies are not. Record and measure the actual copy count and peak memory.
- The byte layout must be unambiguous: width, height, pixel format, color space, orientation and row stride must describe the exact byte sequence. Validate the required payload length using checked arithmetic before any pixel access; reject inconsistent dimensions, stride, format or length. Do not silently reinterpret, crop, rotate or normalize pixels without recording the transformation in frame metadata.
- Do not introduce shared memory, memory-mapped files, temporary-path payload references or explicit lease/release handles in this first design. Reconsider them only if measured latency or memory evidence shows immutable bytes cannot meet the named platform budget; any alternative requires a separately reviewed ownership/lifetime contract before implementation.

**Lifetime, cancellation and failure**

- A completed frame is an immutable snapshot tied to one frame ID, target identity and capture timebase. Later captures must not change earlier payload bytes.
- Cancellation before a complete frame is published must yield an explicit cancelled/uncertain result and no usable partial payload. If the underlying capture call cannot be interrupted, its completion must remain bounded; discard its result after cancellation rather than publishing it to the observation pipeline.
- Truncated, malformed or partially copied pixel data must never be represented as a successful frame. Preserve diagnostic metadata where safe, but return the canonical failure outcome and no accepted payload.
- A resource-limit breach, unsupported pixel format, lost target, capture failure or uncertain completion must remain an explicit outcome using the existing canonical result/status vocabulary. Do not add a second status model in the Port or adapter.
- Bound both per-frame size and aggregate in-flight memory. The Application workflow must not accumulate unbounded frame references; screenshot persistence remains the separate responsibility of the existing screenshot artifact repository.

**Values that remain deliberately unresolved**

- Exact maximum width, height, row stride, payload bytes, number of in-flight frames and capture deadline must be set in a named platform capability profile from the supported target display/MetaTrader configurations and measured peak-memory/latency tests. Do not invent universal numeric limits before the supported Windows target envelope is fixed.
- The concrete pixel format(s) must be selected from actual capture-adapter output and validated on the named Windows configuration. Android remains a separate unsupported decision until a real adapter and device evidence exist.
- The current branch has no executable capture adapter or frame Contract/Port, so this proposal cannot yet establish runtime copy behavior, cancellation guarantees or resource limits.

**Review and closure evidence**

Before changing this gap to SPECIFIED, independently review the fixed immutable-`bytes` representation and approve the concrete pixel-layout vocabulary, failure mapping and named-platform resource profile; verify the one-copy ceiling and bounded in-flight memory. Then require contract tests for immutable ownership, exact buffer-length/layout validation, overflow/degenerate dimensions, cancellation before/during/after capture, malformed/truncated data, concurrent requests, repeated captures, producer-buffer reuse and bounded peak memory. Adapter tests must prove the real capture implementation conforms; mocks alone are insufficient. Preserve the target Windows/MetaTrader build, display/DPI envelope, fixture version, command, measurements and commit SHA. No Android support claim follows from Windows evidence.

### GAP-VIS-03 — Chart evidence inventory and epistemic boundaries (IN REVIEW)

This is a candidate evidence contract for review. It does not define the analytical methods in GAP-ANA-* and does not authorize new Vision modules or duplicate observation schemas.

**Evidence classes**

Every extracted field must be assigned exactly one epistemic class:

1. **DIRECTLY OBSERVED** — text or a UI value legible in the captured frame, with its source region and the exact frame identity. Preserve the raw OCR/text candidate as well as any normalized value. A normalized symbol, timeframe, axis label or displayed numeric value must not erase the original text or ambiguity.
2. **GEOMETRY-DERIVED ESTIMATE** — a value estimated from visible pixels using a separately valid chart viewport and price/time calibration. Examples include approximate candle high/low/open/close, bar boundaries, plotted-line coordinates or volume-bar height. It is never silently promoted to an exact broker/market value. Record the transform/calibration identity, pixel bounds, estimated value, units and propagated error/tolerance.
3. **ANALYTICAL HYPOTHESIS** — an interpretation such as trend, swing classification, support/resistance, pattern, liquidity sweep or regime. These belong to the existing Domain analysis owners, not the Vision extraction layer. Vision must not emit such interpretations as observed facts.

**Minimum field inventory**

- **Chart and target identity:** visible symbol/instrument text, visible timeframe text, chart-pane identity, chart type/mode candidate and target-window association. Missing, truncated or ambiguous labels remain unresolved; do not infer an instrument or timeframe from a familiar chart appearance.
- **Viewport and layout:** outer chart pane, drawable plot viewport, axes/scale regions, sub-panels, visible volume region, chart clipping, overlays and visible UI occlusion. Preserve the distinct bounds owned by the existing chart/layout/viewport readers.
- **Price and time axes:** raw label candidates, pixel locations, ordering, units where legible, axis direction, visible scale-mode evidence and coverage. A scale mode is not established merely because two labels appear approximately linear; scale interpretation and calibration remain governed by the existing geometry owners.
- **Candles and bars:** detected pixel bounds, body/wick candidates, direction/color candidate, clipping and completeness. OHLC values derived from candle pixels are estimates requiring valid calibration and per-field error bounds. Exact OHLC may be reported as directly observed only when the numeric values themselves are legible in the captured UI (for example, an actually visible data panel); the detector must not manufacture exact OHLC from candle shape or hidden data.
- **Volume and overlays:** visible volume-bar geometry, visible indicator/overlay labels and plotted pixel candidates. Numeric volume or indicator values are directly observed only when legible; pixel heights or line positions remain geometry-derived evidence. Do not claim an indicator identity solely from a visually similar curve.
- **Chart/UI state:** visible crosshair/cursor, selected chart/pane, visible zoom/scroll/scale controls and relevant overlays or dialogs. Record only state actually observable in the frame; do not infer hidden terminal state.

**Per-field provenance and uncertainty**

Every field must remain traceable to: frame ID and capture time/timebase; target/chart association; source reader/detector and version; source pixel region/bounding geometry; coordinate-space identifier and any crop/orientation transform; raw candidate; normalized value and units (if any); epistemic class; confidence/uncertainty semantics; visibility/completeness state; and any calibration/transform identity used. A field without sufficient provenance is not eligible for downstream analysis or drawing.

Confidence is detector- and field-specific. Raw confidence values from OCR, candle detection, axis extraction and layout segmentation are not directly comparable and must not be averaged into a universal chart-confidence score. Preserve alternative candidates and disagreement rather than selecting a winner without a defined reconciliation rule.

**Visibility and failure semantics**

The canonical observation Contract must distinguish, without duplicating status definitions across modules, at least these conditions: visible and readable; visible but ambiguous; partially clipped; occluded; unreadable; absent/not present; unsupported chart mode; stale or mismatched frame; and conflicting detector candidates. Missing evidence is not a negative market observation. Partial candles at viewport edges, incomplete time/price axes, dialogs covering the chart, overlapping panes and low-resolution text must trigger field-level degradation or abstention, not silent interpolation.

No Vision component may fill unreadable or missing fields from a broker/terminal API, MetaTrader Python API, MQL5 bridge, terminal memory/IPC, undocumented channel or an unapproved external data feed. The visual-only source-authority boundary remains absolute.

**Evaluation and closure evidence**

Build a versioned, independently labelled frame corpus spanning each claimed client/build, theme, display/DPI, chart mode, zoom/scroll range, pane layout, overlay density and representative clipping/occlusion conditions. Keep training/tuning, validation and final test partitions separated by time/instrument/session where relevant; prevent near-duplicate frames from leaking across partitions. Ground truth must identify whether each label is direct UI text, a calibrated geometric measurement or a human analytical interpretation.

Measure each observation family separately: OCR exact-match/character error and localization; chart/viewport region localization; candle/bar detection precision/recall and boundary error; axis-label localization and scale/calibration residual; field-level completeness, false-positive/negative rates and abstention coverage. Select acceptance thresholds from the intended downstream tolerance and held-out evidence, not from a universal confidence number. Report performance by relevant operating-condition slices, not only one aggregate score.

Before changing this gap to SPECIFIED, approve the field inventory, epistemic classes, provenance schema mapping, visibility/failure vocabulary, per-field confidence semantics and supported chart-mode scope. Before VERIFIED, require deterministic fixtures for every failure state, independent field-level metric reports on held-out frames, provenance/lineage tests and real captured-frame evidence for every claimed client/build. Until then, all extracted values remain unproven capability proposals; no exact OHLC, market state or chart interpretation is claimed.

### GAP-GEO-01 — Coordinate and price/time calibration model (IN REVIEW)

This is a candidate mathematical model for review. It fills only the missing numerical semantics; the exclusive module ownership and transformation stages remain those in the File Responsibility Register.

**Coordinate spaces and composition**

Keep these spaces explicit and typed: captured-image pixels; captured-screen pixels; chart-viewport-local pixels; continuous horizontal `CHART_SLOT` coordinates; timestamp/time; and price. `BAR_INDEX` is a discrete chronological ordinal scoped to one validated ordered series and frame, not a continuous coordinate and not interchangeable with `CHART_SLOT` or `TIME`. Within this canonical representation, lower ordinals identify older bars and higher ordinals identify later bars. Any source-native index with reverse or otherwise different ordering must be normalized at its ingestion boundary; preserve the raw source index and normalization rule in provenance rather than changing the meaning of the Domain coordinate. This ordinal is frame/series-scoped and is not a globally stable bar identity. Image-local-to-screen mapping remains the Vision coordinate mapper's responsibility. The Domain geometry pipeline validates the viewport and scale, solves calibration, evaluates calibration quality, and only then applies forward/inverse transforms. No module may collapse these stages.

A calibration record must be bound to the exact target/chart identity, source frame ID, viewport identity/version, axis observations, scale mode, coordinate origin/orientation and the transformation inputs used to solve it. Pixels from different frames, panes, crops, display origins or target windows must never be combined as if they shared one coordinate system.

**Price-axis model**

- For a verified linear price axis, the candidate mapping is affine in the vertical pixel coordinate: (p(y)=a y+b). The sign of (a) is determined from observed tick ordering and pixel orientation; do not assume that higher prices always correspond to a particular numeric pixel direction.
- For a verified logarithmic axis, fit the affine mapping in log-price space: (ln(p(y))=a y+b), then invert it for price. All anchor prices must be positive and the supported logarithm/base convention must be explicit. Non-positive values, mixed modes or unrecognized scales invalidate this model.
- Reversed axes are handled by the observed mapping direction, not by a separate guessed formula. Percentage, indexed, custom or otherwise unrecognized scale modes remain unsupported until separately specified and validated.
- Only price labels with accepted direct-text evidence and corresponding axis pixel positions from the same frame/region may be calibration anchors. Candle pixels or a visually estimated level cannot be used as an authoritative price anchor.
- Preserve the unrounded estimate and its error bound. Tick metadata is not a prerequisite for fitting a continuous numeric price-axis mapping. Tick quantization is a separate, explicit drawing-stage operation and is permitted only when a valid tick-size source, exact units, instrument identity/revision and source provenance are available and accepted. If tick size/precision is unknown, do not invent decimals or snap a drawing anchor to a guessed tick.

**Price-value state and quantization boundary**

- Keep four epistemic states distinct: (1) raw visible axis text/pixel observation; (2) an accepted, normalized axis anchor; (3) an unrounded calibrated price estimate with a per-axis error bound; and (4) a tick-aligned drawing anchor. A value may move between these states only through an explicit, evidence-preserving validation step. OCR output is not itself an accepted anchor; a calibrated estimate is not an authoritative market-data quote or a tick-valid price.
- The calibrated result remains continuous and unrounded. It carries the numeric value, explicit price unit/scale identity, source frame and viewport/calibration references, and its uncertainty/error bound. If the axis unit or instrument identity cannot be established, the result must remain an unresolved axis value and must not be promoted to a unit-bearing PRICE coordinate.
- Tick size, point size, displayed digits/decimal precision and tick value are distinct facts. No one may be derived from another by assumption. Tick value is not a geometric scale parameter. Preserve source authority states rather than collapsing them: user-supplied values are USER_CONFIGURED (explicitly supplied but not independently verified); visible panel values are VISUALLY_OBSERVED (bound to a frame and raw field evidence but not automatically authoritative); external values are EXTERNALLY_APPROVED only after the source/licensing/security gate. The drawing-tool policy must declare the minimum acceptable state for tick-dependent use. No adapter or workflow may silently upgrade one state to another.
- Instrument tick metadata must be bound to the exact canonical instrument identity and revision, its own metadata revision, explicit unit, source identity/revision, observation/configuration time and authority/verification state. A mismatch, stale fact, ambiguous unit, incomplete source or conflicting specification makes tick-dependent operations unavailable. Broker-specific restrictions remain in `BrokerConstraints`; they must not overwrite intrinsic `SymbolSpecification` facts.
- `scale.py` may consume valid instrument precision/tick context when available, but continuous price-axis calibration must remain possible without it. `coordinates.py` must preserve the unrounded PRICE estimate and its unit/scale context; tick alignment is a separate semantic property, not an implicit property of every PRICE coordinate.
- `transform.py` performs only forward/inverse geometric conversion and returns unrounded values. It must not choose a rounding mode, snap to a tick, or silently round screen coordinates. Pixel integer conversion belongs to the explicit visual-input boundary; price tick alignment belongs to the drawing-tool family that owns the specific tool's anchor semantics.
- `specifications.py` declares, per canonical tool, whether tick alignment is required and references the permitted policy; the owning drawing-family module applies and validates that tool-specific policy. `drawing/constraints.py` may host only a reusable quantization primitive if identical semantics are independently demonstrated across multiple families; it must not choose a tool's rounding mode or tolerance. Do not create a second quantization owner.
- Quantization must retain both the original unrounded estimate and the resulting aligned value, together with the selected deterministic rounding rule, tick metadata identity/revision and quantization displacement. It must never overwrite or erase the calibration result. The displacement is reported separately from measurement uncertainty; where no validated independence model exists, the conservative drawing-error bound must include calibration, interaction-coordinate and quantization contributions without optimistic cancellation.
- A drawing anchor is eligible only when its combined conservative error bound is within the empirically validated tolerance of that exact tool/anchor on the target build. If the tool requires tick alignment and the tick metadata is unavailable, stale, contradictory or below that tool's declared minimum provenance state, the result is BLOCKED/ABSTAIN. A tool that does not require tick alignment may use the continuous estimate only if its own geometric tolerance and all calibration/interaction gates are independently satisfied.
- Required deterministic tests include: continuous calibration with no tick metadata; preservation of unrounded values; no implicit snapping; exact tick multiples; non-multiple values under each explicitly supported rounding rule including tie cases; invalid/zero/non-finite tick sizes; unit mismatch; instrument/revision mismatch; stale/unapproved/conflicting provenance; distinction among digits, point size, tick size and tick value; quantization displacement exceeding tool tolerance; and fail-closed behavior for tick-dependent tools. Real-frame and target-build evidence remains mandatory for VERIFIED status.

**Horizontal time model**

- Do not use a single affine mapping from horizontal pixels to Unix time across the entire chart by default. MT5 chart bars may be evenly spaced by bar slot while their elapsed timestamps are irregular because of weekends, sessions, holidays, missing bars or timeframe boundaries.
- Model the geometric mapping from viewport x-coordinate to continuous `CHART_SLOT` separately from the mapping from slot to timestamp. A `BAR_INDEX` may identify an observed candle only within its source series/frame and must not be inferred as a globally stable coordinate. Timestamp mapping must use accepted visible time-axis labels and other approved visual anchors, with explicit piecewise segments where required.
- A segment must be monotone and must identify its observed anchor interval and uncertainty. Do not interpolate or extrapolate through a detected session gap, missing interval, ambiguous label or unsupported chart mode unless a separately validated rule defines that case. Monotonicity is evaluated over UTC instants, not local wall-clock ordering; daylight-saving folds can produce two distinct instants with identical local clock fields.
- A horizontal pixel may be mapped to an exact timestamp only when the visual evidence and validated mapping justify that precision. Otherwise return an interval/estimate with an error bound or an unresolved result; do not manufacture candle timestamps from a nominal timeframe alone.

**Anchor admissibility and fitting**

- Every calibration correspondence must be traceable to frame-bound Vision evidence, but raw detector provenance and Domain calibration values are separate representations. The canonical `contracts/vision_observations.py` schema (future, not yet present) owns the raw observation identity, target/chart and frame references, viewport/axis-region candidate identity, unmodified label text, source pixel coordinate and coordinate space, detector identity/version, confidence/uncertainty and any crop/display mapping needed to interpret that pixel. `application/market_observation.py` owns acceptance/rejection of the observation envelope and the explicit normalization decision; it must retain the source-evidence reference and rejection reasons. Only an accepted correspondence may enter Domain calibration: it carries the normalized axis value with unit/scale semantics, a typed pixel coordinate, stable source-evidence reference, frame identity, viewport identity/version and axis identity. Domain must not import Vision Contracts or carry OCR engine objects/raw image payloads. The raw label and detector metadata remain retrievable through the evidence reference, not copied into `BarSlotAnchor` or duplicated across layers. Reject ambiguous, clipped, conflicting, unitless, duplicate-position, non-finite, stale or mismatched evidence. All correspondences used in one fit must agree on target/chart, source frame, viewport version and coordinate-frame mapping; axis-region identity must match the axis being fitted. For time evidence, preserve the original timezone representation and compare instants by UTC, not wall-clock fields or timezone-object identity. Timestamp role (bar-open versus bar-close) must be explicit in the source observation and consistent within one time-anchor set; it must never be inferred from timeframe or silently defaulted.
- Every `BarSlotAnchor` must carry an explicit `timestamp_role` of `bar_open_time` or `bar_close_time`. One `bar_slots` anchor set must use exactly one role; mixed-role sets are rejected. The role identifies which instant the bar timestamp represents and must be preserved from the source observation; it must not be inferred from the timeframe or silently defaulted.
- `BarSlotAnchor` is the compact Domain value for the canonical chronological bar-index/time/slot correspondence; it is not the raw Vision observation and is not, by itself, proof that an anchor is admissible. Its `timestamp_role` must be traceable through the accepted correspondence's source-evidence reference. Do not add OCR text, detector versions, image bytes, pixel buffers or other adapter/Contract payloads to this value object. The accepted calibration-input representation must bind its typed pixel/value pair to the same target/chart, frame, viewport identity/version, axis identity and source-evidence reference. Until the observation Contract, acceptance mapping and this binding exist with executable tests, `BarSlotAnchor` construction alone cannot authorize calibration or drawing.
- Anchor sufficiency is model-specific; there is no universal three-anchor rule. A single affine price-axis fit requires at least three distinct ordered anchors for independent residual assessment; two anchors define only a provisional mapping and cannot authorize precision drawing. A viewport-pixel-to-CHART_SLOT affine mapping requires at least two distinct anchors mathematically and a third or independent held-out evidence to assess residual quality. Each piecewise slot-to-time segment requires at least two admissible anchors to define a monotone segment; three or more are required when fitting residuals/uncertainty. No segment may interpolate across a session gap or missing-bar discontinuity.
- The fitting method, outlier handling and weighting must be selected and versioned. A rejected anchor must remain in the evidence record with its rejection reason; robust fitting must not silently discard disagreement.
- Anchor coverage, spacing, conditioning and extrapolation distance must be assessed separately for each axis. Numeric minimum coverage, residual and outlier thresholds remain unset until calibrated against labelled reference frames and the target build.

**Calibration quality, uncertainty and validity**

- Quality assessment must report per-axis anchor count, viewport coverage, residual distribution (including maximum and robust central error), outlier/rejection count, conditioning/degeneracy, uncertainty estimate and in-domain status. A single aggregate confidence score must not conceal a failed axis.
- Propagate uncertainty from text/tick localization, image-to-screen mapping, viewport detection, fitted scale and any pixel-to-slot/time conversion. The resulting conservative error bound must be compared with the tolerance of the specific drawing tool/anchor; if the bound is unavailable or exceeds that tolerance, the transform is not drawing-eligible.
- Reject non-finite values, zero/near-zero scale, duplicate or unordered anchors, insufficient coverage, singular/ill-conditioned fits, unsupported scale modes, out-of-domain requests and any transform whose inverse/round-trip error exceeds its validated bound.
- Calibration is invalidated by target/chart change, viewport or pane change, crop/orientation/display-origin change, resize/DPI change, zoom/scroll, scale-mode/range change, timeframe change, axis-layout change or any observed state transition that can alter the mapping. Until a state-fingerprint/revalidation mechanism is independently proven, a new frame must not inherit a prior frame's calibration automatically.
- A stale or uncertain calibration is a hard stop for drawing, not a condition to retry with relaxed thresholds.

**Reference and acceptance evidence**

Create hand-calculated reference anchors for linear, logarithmic and reversed price axes; horizontal slot/time mappings with regular intervals, session gaps, missing bars and irregular labels; and degenerate/outlier/clipped/ambiguous cases. Add deterministic forward/inverse round-trip and property-based tests over the declared valid domain, with explicit out-of-domain and non-finite rejection tests. Test that changing each invalidation input makes the old calibration unusable.

On each claimed Windows/MetaTrader build, collect labelled frames across supported display/DPI, zoom, scroll, viewport and scale settings. Measure pixel-to-price error, pixel-to-slot/time error, residual and coverage distributions independently; derive tolerances from the actual drawing-tool requirements and held-out evidence. Preserve build, display profile, frame fixture version, calibration algorithm/version, command, measurements and commit SHA. Mocks and synthetic anchors alone do not prove real-client calibration.

Before changing this gap to SPECIFIED, approve the scale-mode inventory, equations, horizontal slot/time semantics, anchor admissibility, fitting/outlier method, uncertainty propagation, invalidation triggers and target-build error budget. Until then, calibration is not established and no precision drawing claim is permitted.

### GAP-DRAW-01 — Per-build capability matrix and support semantics (IN REVIEW)

This is a candidate matrix contract for review. The domain catalog defines what the system understands; it does not establish that a corresponding control exists or works in a particular MetaTrader client/build. Do not duplicate the canonical tool/family inventory from the File Responsibility Register.

**Unit of capability**

The matrix key is the tuple: canonical domain tool ID × platform × exact MetaTrader client edition/build × relevant UI/chart mode. A statement such as “MT5 supports this tool” is too broad. Desktop and mobile, different client builds, chart modes and localized UI surfaces must not inherit one another's evidence.

For every canonical ID emitted by the existing drawing catalog, the matrix must contain one current record for each explicitly claimed target profile and each operation (`create`, `select`, `edit`, `delete`). The same profile may therefore have multiple operation records, but no duplicate record for the same tool/profile/operation tuple. Missing rows are UNVERIFIED, not implicitly supported. Do not add a second tool registry or copy family geometry into the matrix.

**Capability dimensions**

Record these as separate evidence fields; do not collapse them into one optimistic Boolean:

- **Visible availability:** the corresponding menu/toolbar control is visibly present or discoverable through an observed UI path in the named build/profile.
- **Canonical mapping:** the observed UI control is independently mapped to exactly one canonical domain tool ID. Preserve the observed localized label and UI path; localization must not change the canonical ID.
- **Activation:** the visible control can be activated through the approved, allowlisted visual interaction path without invoking hidden APIs or undocumented terminal channels.
- **Operation-specific capability:** each `create`, `select`, `edit` and `delete` row has its own observed preconditions, action result and independent read-back appropriate to that operation. A successful `create` row says nothing about the other operations.
- **Shared prerequisites:** visible availability, exact canonical mapping and activation are recorded once per tool/profile evidence set and referenced by each operation row; they are not silently inferred from a catalog entry.

**Disposition vocabulary**

- **SUPPORTED** — every prerequisite and operation-specific postcondition required for that exact tool/profile/operation tuple has direct, reproducible evidence on the named profile.
- **UNSUPPORTED** — direct evidence shows the capability is absent, disabled or unusable under the stated profile/preconditions. Record the observed reason and scope; do not generalize beyond that profile.
- **NOT APPLICABLE** — the capability has no meaningful interpretation for the explicitly named platform/chart mode, with a reason approved for that scope. This is not a substitute for missing evidence.
- **UNVERIFIED** — evidence is missing, incomplete, ambiguous, stale or not independently reproducible. This is the default disposition until the required evidence exists.

Only SUPPORTED capabilities may be offered to the selector. UNSUPPORTED, NOT APPLICABLE and UNVERIFIED entries must fail closed. No fallback to a visually similar but unverified tool is allowed. A catalog entry or vendor help page alone cannot produce SUPPORTED.

**Required matrix record**

Each operation row must preserve: canonical tool ID and catalog/specification version; platform and exact client edition/build; OS version; display resolution and DPI/scaling; UI locale; chart mode/type and pane/layout; operation ID; shared visible-availability/mapping/activation evidence references; operation preconditions; expected and observed operation-specific state; independent read-back evidence; exclusions; disposition/rationale; capture/fixture ID; test procedure/version; observation date; reviewer and artifact location. The neutral schema is `contracts/drawing_capabilities.py`; the adapter assembles it, and the selector consumes it read-only. Use explicit unknown values rather than omitting a field whose absence affects the conclusion.

The platform adapter's mapping from a canonical ID to a vendor UI control must be explicit, versioned and evidence-backed. Do not hardcode a presumed vendor enum or assume that a UI label is stable across builds/locales. The mapping remains an adapter concern; Domain catalog and specifications stay platform-neutral.

**Scope and separation of concerns**

- This gap proves only per-profile/per-operation platform capability and its evidence disposition. It does not decide semantic suitability.
- Exact anchor count/order, geometry, precision, static properties and geometric snapping belong to GAP-DRAW-02.
- Exact click/key ordering, modifier-key timing, focus loss, cancellation and held-input release belong to GAP-DRAW-03.
- Object identity, matching, ownership, update/delete eligibility and safe lifecycle behavior remain under GAP-LIFE-01.
- Market-condition suitability and canonical drawing-tool choice belong only to GAP-DRAW-04. Availability is necessary but never sufficient for semantic selection.
- Windows evidence does not establish Android support. Android remains unverified/unsupported until a separate real-device capability profile and evidence exist.

**Acceptance and closure**

First enumerate every canonical tool ID from the existing catalog and reconcile it against the matrix with no unexplained omissions or duplicate mappings. For each claimed build, capture reproducible evidence of the UI path, activation and independent object-class read-back for every SUPPORTED row. Negative evidence must record the tested preconditions and distinguish genuinely unsupported from simply not found. Re-run the matrix after a client/build, locale, UI-layout or adapter-mapping change that could affect the result.

Before changing this gap to SPECIFIED, approve the matrix schema, profile key, disposition rules, required capability dimensions and the complete canonical-ID coverage. Before VERIFIED, independently reproduce every claimed SUPPORTED/UNSUPPORTED/NOT APPLICABLE disposition on its named target profile and retain the evidence artifacts. Until then, no drawing-tool support or platform parity claim is established.

## 4A. Cross-gap ownership adjudication

The File Responsibility Register is the sole authority for file-level ownership. This section fixes the gap boundaries only:

| Gap | Owns | Explicitly does not own / hand-off |
|---|---|---|
| GAP-ANA-05 | Final time-bounded market-regime classification from validated specialist findings | Does not calculate specialist measures; hands classified regime to market snapshot/consumers. |
| GAP-ANA-06 | Analysis coverage, specialist eligibility, dependency/order, partial results and analytical orchestration | Does not classify the final regime (ANA-05) or choose drawing tools (DRAW-04). |
| GAP-DRAW-04 | Semantic eligibility/ranking of canonical drawing-tool IDs for an accepted finding and validated market context | Does not choose analysis methods, inspect build capability, activate UI or compile interaction sequences. |
| GAP-DRAW-01 | Per-profile/per-operation platform capability evidence and disposition | Does not decide market suitability, geometry, interaction sequence or object ownership. |
| GAP-DRAW-02 | Per-tool anchors, geometry equations, static properties and geometric snapping | Does not own modifier-key timing, UI action order, build support or object lifecycle permission. |
| GAP-DRAW-03 | Visible UI activation and ordered interaction mechanics, cancellation and input-release behavior | Does not own semantic tool choice, geometry, platform capability truth or object matching. |
| GAP-LIFE-01 | Object identity, normalization, duplicate grouping, matching, ownership, lifecycle eligibility and per-object verification tolerances | Does not own UI operation availability or input sequencing. |
| GAP-VIS-01 | One immutable `bytes` frame payload in the existing `visual_frame.py` metadata Contract, with bounded ownership/lifetime semantics | Does not create a second payload Contract/Port or decide Vision meaning; platform resource ceilings remain evidence-gated. |
| GAP-GEO-01 | Typed coordinate spaces, axis mappings, model-specific anchor sufficiency, uncertainty and invalidation | Does not perform pixel detection, UI dispatch or market analysis. |

No status is upgraded by this adjudication. IN REVIEW means a candidate design still needs independent review and target-profile evidence; OPEN means the capability/method specification remains incomplete. The three levels (document ownership, implementation/test, real-platform verification) must be reported separately.
## 4B. Analytical ownership, measure taxonomy and uncertainty boundaries

These adjudications refine existing owners and gaps; they do not authorize a new module, Contract, Port, runtime registry or duplicate inventory.

### Calculation versus interpretation

Use the following distinct levels:

1. **Visual observation:** a candidate extracted from a frame, with field-level provenance, coordinate space, visibility and detector-specific uncertainty (VIS-02/VIS-03).
2. **Normalized input:** validated price/volume/time series and instrument/timeframe identity. It is not an analytical conclusion.
3. **Derived measure:** a reusable, numerically defined quantity with stable semantics, units, parameters/lookback, warm-up and missing-data behavior. It has exactly one formula owner among the existing specialist modules.
4. **Method-local intermediate:** a calculation used only inside one specialist method and not independently consumed as a stable measure. It remains inside that method and is not promoted into a second measure catalogue entry merely because it has a formula.
5. **Specialist finding:** a method-specific interpretation/predicate that references its inputs and measure versions; it must not copy a formula owned elsewhere.
6. **Regime classification:** the final time-bounded market-state decision, owned only by `market_regime.py` from validated findings.

ANA-01 specifies specialist method variants and their interpretations. ANA-02 records only independently reusable measures and their single existing formula owner. The two records must cross-reference the same owner without maintaining duplicate ownership tables or a second runtime registry. A consumer references the canonical measure/finding and preserves its version/provenance; it does not reimplement the formula. If the boundary between a reusable measure and a method-local intermediate is unclear, keep it method-local and mark the inventory decision OPEN until an explicit evidence-based decision is recorded.

### Range, balance, retest and reversal-candidate ownership

The File Responsibility Register assigns `market_structure.py` the source-finding responsibility for structural range/balance, structural breaks/breakouts and retest evidence derived from validated swing/price structure. It does not own volatility calculations, trend-strength scoring or final regime classification. `volatility.py` supplies independent volatility measurements; low volatility or compression alone is not proof of range/balance. `trend_analysis.py` owns trend direction/strength/persistence and trend invalidation/failure evidence. A reversal candidate is a composite, provisional hypothesis requiring explicitly defined structural and trend evidence; it is not a final regime label and must preserve contradictory/insufficient evidence. `market_regime.py` alone classifies the final regime from these specialist findings and uncertainty. These ownership statements do not choose numerical thresholds or a trading methodology; those remain OPEN under ANA-01/ANA-05 until validated.

### Three non-interchangeable confidence layers

- **VIS confidence/uncertainty:** quality of one observed field/detection in a particular frame and operating condition. It is detector/field-specific and does not prove the underlying market fact.
- **ANA confidence/uncertainty:** support for one specialist finding under that method's validated evidence and calibration. It is not a direct copy of VIS confidence.
- **REGIME uncertainty:** ambiguity or conflict among validated specialist findings in a time-bounded state. It is not the arithmetic mean or maximum of specialist scores.

No layer may silently copy, average, rescale or reinterpret another layer's raw score. Any cross-layer aggregation requires an explicitly versioned, independently calibrated model, documented correlation treatment and held-out validation. Preserve raw evidence, alternatives, missingness and contradictions alongside any derived score. A numeric score is not a probability unless probability calibration has been demonstrated for that exact output family and operating envelope.
### ANA-03 — Evidence lineage, dependence and independent-contribution policy

**Exclusive ownership.** Each specialist module owns the meaning and calibration of confidence for its own finding family. The existing domain/analysis/finding.py file owns the canonical internal Domain finding/provenance value model; domain/analysis/confluence.py remains the sole Domain owner of the deterministic policy that classifies evidence dependence for confluence eligibility and applies that policy when aggregating findings. The finding model does not own specialist formulas, pairwise policy, same-scope conflict classification (analysis_conflicts.py), cross-timeframe reconciliation (timeframe_reconciliation.py), evidence-reference correlation/manifest completeness (application/evidence_workflow.py), persistence, or a statistical correlation model. contracts/analysis.py carries typed neutral boundary DTOs only; intelligence/analysis_engine.py coordinates and must not reproduce the policy. No generic identifier module, duplicate Contract, Port or runtime registry is authorized.

**Lineage that must be preserved.** Every finding submitted for confluence must retain stable references to its instrument, timeframe, exact reference interval and source observation(s); frame/field references where visually derived; input-series identity/version; measure identity/version and parameterization; method identity/version; and parent finding/derivation references. Missing lineage is explicit, never silently replaced by inferred identifiers. A consumer must be able to trace a finding back through derived measures to its primary observations without relying on display names or specialist module names.

**Dependency classes are distinct and must not be collapsed into one correlation score:**

1. *Shared primary origin:* findings descend from the same observation, frame field, candle/source record or source event.
2. *Shared derivation:* findings consume the same derived measure, intermediate result or upstream finding/version.
3. *Overlapping input:* findings consume intersecting source intervals or overlapping subsets of the same input series. Compare actual interval and source-record identities; do not infer overlap from timeframe labels alone.
4. *Common causal input:* nominally different observations/measures depend on a shared upstream cause or data-generation path, where that dependency is evidenced.
5. *Statistical correlation:* an empirically measured relationship between outputs. This is not equivalent to shared lineage and cannot be inferred merely from common inputs; absence of a shared identifier cannot prove statistical independence.

**Conservative eligibility rules.**

- Any demonstrated shared primary origin, shared derivation or overlapping source records makes the affected findings DEPENDENT for independent-confirmation counting. They may remain visible as separate analytical interpretations and contribute to coverage, but they must not multiply independent support.
- A demonstrated common causal input is DEPENDENT unless a validated method-specific analysis establishes that the relevant evidence contribution is independent for the intended claim.
- Missing, incomplete or unverifiable lineage is UNKNOWN. UNKNOWN evidence remains visible but receives no independent-confirmation credit and cannot increase confluence strength/confidence as if independent.
- INDEPENDENT is permitted only when complete lineage is available, no disqualifying shared dependency is identified, and the independence claim is supported by a documented, versioned method-specific validation for the exact method pair, claim scope and operating envelope. Different specialist names, different formulas, disjoint time windows or different output values alone are insufficient. No such validation evidence has been established at this checkpoint; therefore the safe implementation default is UNKNOWN/ineligible for every pair, and no positive INDEPENDENT result may be emitted until its validation basis is reviewed and versioned.
- Statistical correlation, if used, requires a separately specified and validated model, target population/operating envelope, leakage-controlled data, uncertainty and drift analysis. It must not be silently substituted for lineage analysis. Until such evidence exists, no statistical independence or correlation coefficient is claimed.
- Confluence must preserve original findings, lineage, dependency disposition, rationale and policy version. It must not discard contradictions, rewrite source confidence, or average raw VIS/ANA/REGIME scores. Any numeric aggregation requires its own calibrated, validated model; otherwise report coverage and dependency-qualified evidence without a probability claim.

**Reference-window and conflict boundaries.** Use explicit half-open reference intervals [start, end) with timezone/clock basis and source-series identity. Findings for the same instrument/timeframe and the same exact reference scope may be passed to analysis_conflicts.py for same-scope contradiction classification. Findings from the same timeframe but different reference intervals are not automatically same-scope conflicts: preserve them as separately time-bounded findings, do not silently select the latest or a winner, and do not call them independent merely because the intervals differ. If their source records or intervals overlap, classify them as DEPENDENT for independent-contribution counting; if lineage is insufficient, classify independence as UNKNOWN. Non-overlapping windows are not, by themselves, proof of independence. Cross-timeframe comparison remains the responsibility of multi_timeframe_alignment.py followed by timeframe_reconciliation.py; confluence must not perform either operation.

**Required outcomes.** The policy must return explicit INDEPENDENT, DEPENDENT or UNKNOWN disposition per proposed independent contribution, with machine-reviewable reason codes and references to exact lineage/policy version. Missing lineage, unsupported method, stale inputs, unresolved conflict or insufficient validation must fail closed to UNKNOWN or ineligible—not to INDEPENDENT. Thresholds for statistical dependence, partial-overlap materiality or numeric confidence aggregation are not invented here; any such threshold requires a separately justified, validated method-specific decision before implementation.

**Evidence workflow separation.** application/evidence_workflow.py and observability/evidence_recorder.py correlate operation/observation/artifact identifiers and validate evidence-manifest completeness; they do not classify analytical independence or statistical correlation. confluence.py consumes provenance references and applies the ANA-03 policy; it does not own capture, redaction, artifact persistence or evidence-manifest lifecycle.

**Comparison semantics — pairwise, scoped and non-transitive.**

- A dependence disposition is a relation between two explicitly identified findings for one proposed independent-contribution comparison; it is not an intrinsic confidence value or a single-finding label. The result must identify both finding IDs and immutable revisions, the comparison scope, policy ID/version, disposition, reason codes and the exact lineage references that support the decision.
- The relation is symmetric for the same pair and policy version. It is not assumed transitive: from A DEPENDENT-on B and B DEPENDENT-on C, the implementation must not infer a new A/C relation without comparing their actual lineage. Likewise, one INDEPENDENT pair does not make either finding independent of a third finding.
- Confluence evaluates each candidate against the already accepted contribution set using explicit pairwise comparisons. A candidate receives independent-confirmation credit only when every required comparison is INDEPENDENT under the validated policy and the finding is otherwise eligible. Any DEPENDENT comparison excludes duplicate independent credit; any UNKNOWN comparison fails closed and grants no independent credit. Preserve all findings and pairwise outcomes; do not collapse them into an undocumented graph score.
- Comparisons are scoped to the same canonical instrument identity and compatible claim/reference scope. Cross-timeframe alignment and reconciliation remain exclusively with multi_timeframe_alignment.py and timeframe_reconciliation.py. Confluence must not compare different timeframes by inventing a normalization or precedence rule.

**Minimum provenance data semantics for the existing analysis Contract.** This is a field-level requirement for the already assigned `contracts/analysis.py`, not authorization for a new Contract, registry or Domain import. The neutral finding/provenance representation must be able to carry:

1. Stable finding identity and immutable finding revision; canonical instrument identity and identity revision; timeframe identity; finding family/type; and exact reference interval.
2. Source observation identifiers and immutable revisions. For visual evidence, include frame/artifact identity and revision plus the exact observation/field reference within that frame. A screenshot reference without a field/observation reference is insufficient to identify the evidence actually consumed.
3. Input-series identity and immutable version/revision, plus exact source-record identifiers or a lossless, explicitly versioned range/coverage representation. A display symbol or timeframe label alone is not a series identity.
4. Every reusable derived measure identity/version, its canonical owner reference, complete parameterization and units, and exact upstream input references. A digest may assist comparison but must not replace inspectable identity, version and parameters.
5. Method identity/version, method-family confidence semantics/version, required input scope, and parent finding/derivation references. Parent references must identify immutable revisions, not mutable display labels.
6. Explicit provenance completeness/quality and missing-reason data. Absence, unknown, not-applicable and redacted references are distinct states; missing fields must never be filled by guessed IDs or silently treated as an empty dependency set.
7. Temporal provenance that distinguishes event/reference time, source-observation time and ingestion/recording time. These timestamps are not interchangeable. Each instant must be timezone-aware and retain its declared source clock/timezone basis where available.
8. The explicit confluence evaluation target/claim reference and its immutable revision, so findings are combined only for the same approved analytical question or scenario claim. A finding's family/type is not itself proof that it supports every target claim; the Domain policy must validate compatibility. Do not infer the target from display text.

Parent/derivation references form an acyclic directed lineage graph over immutable finding/measure revisions. Cycles, dangling references, revision mismatches and self-reference are invalid lineage and must fail closed; the Contract carries references only and does not traverse or validate the graph.

**Canonical Contract ownership mapping — no universal identity Contract.**

- `contracts/market_data.py` is the canonical boundary owner for market-observation, source-record, input-series and timeframe identity/revision references, plus neutral timestamp/interval metadata, source clock/timezone provenance and explicit ambiguous-local-time fold evidence. It must not implement temporal comparison or analysis lineage policy.
- `contracts/analysis.py` owns analysis-specific finding, claim-target, method, measure and immutable derivation-reference fields, confidence metadata, provenance-completeness states and pairwise confluence disposition/result data. It references the canonical market-data identity/temporal fields; it must not redefine their schema.
- `contracts/chart_objects.py` and `contracts/chart_state.py` own chart-object and chart-state identity/provenance specific to those boundaries. Their domain-specific identity fields must not be imported or repurposed as a generic analysis/source identifier.
- Do not create a universal `identifiers.py`, parallel provenance Contract, timestamp Contract, registry or new Port merely to share primitive field names. Keep the canonical data in the two existing Contracts above and use explicit mapping at the boundary.
- Historical read-back at commit `fd4806f651d0d9a5021125a04e1ff9dbd9eb6d91` found these Contracts to be Docstring-only. At the current implementation checkpoint, both existing Contracts contain typed immutable DTOs and executable shape tests; the Domain finding model and price-series/temporal value objects are separately implemented without importing Contracts. The Application mapper is now implemented and has isolated preservation/failure tests; this is not evidence that specialist producers, Intelligence coordinators or Domain policies are connected at runtime. Do not silently duplicate any canonical type.

The Contract remains data-only: no lineage traversal, interval-overlap decision, freshness decision, dependency classification, calibration, statistical calculation, I/O or callable Protocol belongs there. Domain validation and policy remain in their assigned owners.

**Temporal and interval invariants required by ANA-03.**

- Reference intervals are half-open `[start, end)`; both endpoints are timezone-aware instants, and `start < end` is mandatory. Normalize comparison to a common instant basis without discarding original source clock/timezone provenance. Naive timestamps, guessed local offsets and unresolved daylight-saving ambiguity are invalid/unknown, never silently repaired.
- Two intervals overlap only when their input-series identity/version is the same, or an explicit validated mapping proves they refer to the same underlying ordered source series, and `max(start_a, start_b) < min(end_a, end_b)`. Adjacent intervals whose end/start are equal do not overlap. Timestamp overlap across unrelated series does not by itself establish shared input.
- Shared immutable source-record identity establishes shared origin even if reported reference intervals differ. Conversely, different record IDs do not prove independence if series/derivation/common-cause lineage is shared or incomplete.
- Temporal comparison must use the canonical semantics owned by `domain/market_data/temporal.py`; freshness thresholds remain owned by `data_freshness.py`. Neither the Contract nor confluence may read the system clock. Any age/freshness assessment must receive an explicit reference instant and preserve its provenance.

**Reason-code and failure semantics.** Use stable machine-readable reason codes, at minimum: `SHARED_PRIMARY_ORIGIN`, `SHARED_DERIVATION`, `OVERLAPPING_SOURCE_RECORDS`, `OVERLAPPING_SERIES_INTERVAL`, `COMMON_CAUSAL_INPUT`, `LINEAGE_MISSING_SOURCE`, `LINEAGE_MISSING_SERIES_IDENTITY`, `LINEAGE_MISSING_SERIES_VERSION`, `LINEAGE_MISSING_REFERENCE_INTERVAL`, `LINEAGE_MISSING_METHOD_VERSION`, `LINEAGE_MISSING_MEASURE_VERSION`, `LINEAGE_MISSING_PARAMETERS`, `LINEAGE_INCOMPLETE_PARENT`, `LINEAGE_CYCLE_OR_DANGLING_REFERENCE`, `INPUT_STALE`, `SAME_SCOPE_CONFLICT_UNRESOLVED`, `METHOD_UNSUPPORTED`, `POLICY_UNSUPPORTED`, `INDEPENDENCE_VALIDATION_INSUFFICIENT`, `INDEPENDENCE_VALIDATED`, `LINEAGE_DUPLICATE_IDENTITY` and `LINEAGE_PROVENANCE_INCONSISTENT`. Pairwise comparison is defined only for findings with exactly equal `TargetClaimIdentity` and `AnalysisScopeIdentity` (including revisions); a target-claim or scope mismatch excludes the pair from comparison and is not emitted as a pairwise reason code. Codes may be extended only through a versioned policy change; prose-only explanations are insufficient. The policy result must preserve evidence supporting every code in a dedicated per-reason record: each reason code maps to its own evidence references and/or explicit input-field paths. General lineage evidence must remain separate from `validation_evidence`, which is reserved for method-pair independence validation. Invalid Contract data must be rejected at the boundary, while incomplete but representable lineage yields UNKNOWN/ineligible. Stale or unresolved-conflict findings remain visible but cannot receive independent-contribution credit. The implementation must not invent a numeric dependency threshold.

**Confidence and calibration boundary.**

- Each specialist must declare the meaning, scale, direction, valid range, uncertainty/sufficiency states and calibration status of its own confidence output. The method identity/version and calibration dataset/version/operating envelope must be traceable whenever calibrated probability semantics are claimed.
- Uncalibrated scores may be retained as method-local evidence but cannot be compared, averaged, ranked across families or interpreted as probabilities. Calibration for one family/version does not transfer to another family, method version, timeframe or operating envelope without validation.
- Confluence may preserve confidence metadata and apply dependency eligibility. It does not calibrate, rescale, average, maximize or otherwise combine raw specialist confidence. A future numeric confluence score requires a separately specified and independently validated model with leakage controls, dependence treatment, uncertainty bounds and drift monitoring; until then report eligible coverage and explicit evidence dispositions only.

**Required test partition and evidence.** The dedicated unit test owner for the pure ANA-03 policy is `tests/unit/test_confluence.py` (existing executable Domain policy owner; 22 test methods at the 2026-12-27 pairwise-assessment/freshness-integration checkpoint). The shared Domain finding model is tested separately by the existing `tests/unit/test_analysis_finding.py`; market-data identity invariants use the existing `tests/unit/test_market_data_invariants.py`. Temporal primitive semantics are owned by the existing `tests/unit/test_temporal.py`, which currently contains 21 executable tests. These paths test distinct owners and must not become production modules or shared policy registries. The confluence test matrix must include pair symmetry/non-transitivity; shared source and immutable revision; shared measure/parent derivation; source-record overlap despite differing labels/windows; same-series partial interval overlap; adjacent non-overlap; unrelated-series same-time intervals; common causal input; incomplete lineage; stale inputs; unresolved conflicts; unsupported/unvalidated independence; preserved contradictions; no raw confidence transfer/aggregation; stable reason codes and policy-version traceability. Temporal tests must cover aware/naive instants, offset normalization, DST ambiguity, interval ordering, half-open boundaries, overlap, adjacency, event/observation/ingestion distinction and deterministic age with caller-supplied reference instant. Fixtures must be deterministic and source-labelled; mocks alone do not prove empirical independence or calibrated confidence.

### GAP-TEMP-01 — Canonical temporal primitives and interval semantics (OPEN)

**Exclusive owner and boundary.** `domain/market_data/temporal.py` is the sole pure Domain owner of timezone-aware instant, interval, ordering, conversion and deterministic age semantics. `contracts/analysis.py` and `contracts/market_data.py` may carry neutral timestamp/interval values and source-clock provenance only. `data_freshness.py` owns freshness classification against explicit thresholds; `market_session.py` owns supplied calendar/session interpretation; `candle.py` owns OHLCV invariants; `multi_timeframe_alignment.py` owns cross-timeframe alignment. No duplicate temporal schema/helper module is authorized.

**Required temporal value semantics.**

- An instant used for comparison must be timezone-aware. Equivalent instants with different explicit UTC offsets compare equal after normalization; retain original source offset/timezone/clock-basis metadata when supplied.
- Naive timestamps are rejected where an instant is required. Do not infer the machine timezone, broker timezone, exchange timezone or local daylight-saving offset. Ambiguous/nonexistent local wall times require explicit source disambiguation; otherwise return an explicit invalid/unknown outcome.
- A valid interval is half-open `[start, end)` with both endpoints valid instants and `start < end`. Empty and reversed intervals are invalid. Adjacent intervals do not overlap; overlap is defined by strict intersection, not inclusive endpoint contact.
- Distinguish event/reference time, observation/capture time and ingestion/recording time. Their semantic roles must be explicit and must never be substituted for one another.
- Age and ordering calculations are deterministic functions of supplied instants. The Domain owner must not read wall clock, monotonic clock, OS timezone configuration, network, broker calendars or terminal state. The caller supplies the reference instant; Application owns acquisition of current time where needed.
- Conversion/normalization must preserve the represented instant and must not silently round, truncate precision, drop timezone information or change interval closure semantics.
- Invalid input must be rejected explicitly; missing/unknown time must remain unknown rather than being replaced with zero, epoch, current time or a guessed timeframe boundary.

**Required tests.** `tests/unit/test_temporal.py` is the existing executable test owner and currently contains 21 tests. Maintain coverage for offset-equivalent instants; naive timestamp rejection; ambiguous/nonexistent DST local-time rejection; interval start-before-end validation; empty/reversed intervals; exact half-open boundary and adjacency behavior; overlap symmetry; event/observation/ingestion separation; deterministic age with caller-supplied reference instant; and proof that no system clock or I/O is accessed. Property-based tests should cover ordering, normalization and interval-overlap invariants. No live MT5 dependency is allowed in these unit tests.

**Closure evidence.** The typed, deterministic, side-effect-free implementation and 21 temporal/provenance tests now exist and pass the CPython 3.13/3.14/3.15 CI matrix. GAP-TEMP-01 remains OPEN pending independent code review, consumer-boundary verification, timezone database/source-clock provenance review and any additional edge cases identified by that review. Any platform timezone/calendar interpretation beyond neutral instant semantics requires a separate explicit input contract and must not be hidden inside this module.

### Canonical drawing-tool inventory prerequisite

The family files listed in the File Responsibility Register are ownership boundaries, not a complete list of canonical tool IDs. A filename, family label, UI label or vendor constant must never be treated as a canonical ID. `specifications.py` must define each stable platform-neutral tool ID and its semantic schema exactly once; `drawing_tool_catalog.py` must compose and enumerate those specifications deterministically, reject duplicate/missing IDs and expose no runtime support claim. Each ID must map to exactly one geometry owner. The adapter's per-build/per-operation matrix references these IDs; it must not create another catalogue. At baseline commit `dd1853628318324d5909f59f24da03956abaa07b`, both files contain documentation only and no executable IDs/catalog entries have been independently enumerated, so DRAW-01 and DRAW-02 remain IN REVIEW/OPEN as recorded and no tool support is established.

## 5. Method-specific completion records

The register above identifies the missing work; it does not prescribe one trading methodology or invent parameter values. The following rules govern completion:

1. Do not choose swing/pivot confirmation, trend classification, pattern geometry, support/resistance clustering, supply/demand predicates, liquidity-sweep confirmation, momentum/volatility measures or session interpretation by intuition. Record the chosen method variant and rationale before implementation.
2. Every numeric threshold must have units, scope, derivation/rationale, boundary behavior and a validation basis. A threshold without evidence is a proposal, not an accepted rule.
3. Every method must state what it cannot infer. Visual resemblance is not proof of OHLC, ownership, a chart pattern, liquidity or future price direction.
4. Correlated measures must not be counted as independent confluence. Contradictions and missing evidence must remain visible.
5. Where multiple legitimate method variants exist, record the alternatives and obtain an explicit project decision rather than silently selecting one.
6. No method may produce a guaranteed forecast, order instruction or authority to trade.

## 6. Drawing-tool completion record

The existing drawing-family ownership inventory in the File Responsibility Register is the canonical list of owners. Do not reproduce or fork that inventory here.

For each canonical tool ID, the detailed record must be completed in this document or a directly linked method record using these fields:

- canonical tool ID and existing family owner;
- exact per-platform/client/build/operation disposition and evidence reference (GAP-DRAW-01);
- anchor count, names, order and coordinate semantics;
- geometry equation/construction, extension and degeneracy behavior;
- tick/precision/tolerance policy;
- static properties/defaults and geometric snapping semantics (GAP-DRAW-02); modifier-key behavior is excluded and belongs to GAP-DRAW-03;
- object identity, matching, ownership and update/delete eligibility references (GAP-LIFE-01); platform operation availability is recorded only in GAP-DRAW-01;
- visible UI interaction sequence and expected dispatch postconditions (GAP-DRAW-03), not geometry or semantic verification;
- independent semantic/geometric verification predicates and justified tolerances, owned by the existing lifecycle verification owners under GAP-LIFE-01;
- unsupported cases, failure outcomes and reference fixtures/tests, each mapped to its single owning gap.

A family is not complete because one representative tool works. Each canonical tool ID and each claimed build requires its own evidence-backed disposition.

## 7. Closure and change control

- Resolve gaps in dependency order, while keeping GAP-ACC-01 evidence indexing active throughout: (1) establish visual payload/observation quality and price/time calibration (VIS-01/02/03, GEO-01); (2) specify and test specialist methods/measures, confidence, multi-timeframe behavior and analytical coverage (ANA-01/02/03/04/06), then final regime classification (ANA-05); (3) enumerate canonical drawing-tool IDs in the existing specifications/catalog; (4) complete per-tool geometry and static properties (DRAW-02); (5) establish exact per-build/per-operation capability evidence (DRAW-01); (6) map accepted findings to optional drawing intent (INT-01), then perform market-aware semantic tool choice (DRAW-04); (7) specify visible UI interaction sequences (DRAW-03); (8) complete object identity, lifecycle safety and independent post-draw verification (LIFE-01). Do not skip a prerequisite or infer completion from a downstream artifact.
- Work only within existing owners and test paths. If ownership is genuinely missing, first update the File Responsibility Register with evidence and a non-duplicative decision; do not create a placeholder.
- Update this register and the affected owner/test references atomically when a gap is specified. Re-read all affected documents after each change.
- A gap becomes VERIFIED only after the executable and relevant real-platform evidence is independently reproduced on the recorded commit.
- If the branch HEAD changes during a review, stop and re-baseline before further edits.
- Record the exact commit SHA and Git tree SHA for every source/test inventory and evidence checkpoint; never carry forward a count or status from a different tree without re-reading it.
- A successful syntax/architecture-guard workflow is evidence only for the commands it actually ran; it does not establish product behavior, package installation, dependency reproducibility, visual accuracy or real-client support.
- No gap closure authorizes trading functionality, hidden MetaTrader APIs, MQL5 bridges, terminal memory/IPC or undocumented data channels.

## 8. Critical acceptance and proof matrix

The three critical requirements in Section 2 must each be closed through all applicable rows below. The matrix is intentionally evidence-oriented; a checked document row alone does not establish runtime capability.

| Critical capability | Specification proof | Implementation/test proof | Real visual-client proof | Required failure behavior |
|---|---|---|---|---|
| Comprehensive chart analysis | Every approved specialist has a versioned method record, inputs, parameters, limitations and reference vectors; complete coverage/ownership matrix has no unexplained gaps or duplicate formulas. | Executable deterministic tests cover positive, negative, boundary, missing, stale, contradictory and partial evidence; numerical outputs match independent reference vectors. | Named client/build fixtures prove source observations and findings retain frame/timeframe provenance; no hidden market-data channel. | Abstain or return partial/unknown/conflicting findings when evidence is insufficient. |
| Market-aware selection | Regime dimensions/transitions and method/tool eligibility matrix are fully specified with justified thresholds and decision rationale. | Deterministic tests cover every approved context, candidate, tie, unsupported capability, stale state and no-selection path. | Capability matrix and UI observations confirm selected tools exist and behave as specified on each claimed build. | Select no method/tool when uncertain, unsupported, stale or contradictory; never substitute an unverified tool. |
| Accurate chart drawing | Per-tool anchors, equations, coordinate spaces, precision, tolerances, properties, lifecycle and verification predicates are specified. | Geometry/property/transform tests, property-based and boundary tests, action-sequence tests, cancellation and independent postcondition tests pass. | On each claimed build, calibration and drawing fixtures demonstrate measured anchor error within justified tolerance and independent visual read-back confirms object semantics. | Do not claim success if calibration is stale, interaction is ambiguous, drawing differs from intent or read-back cannot verify it. |

For every proof item record repository commit, requirement/gap ID, test or fixture version, command, environment, client/build, observed result and evidence location. A missing artifact means NOT PROVEN, not passed. A gap may be marked VERIFIED only when all applicable proof layers pass.

## 9. Current determination

At version 1.3.3,

No executable source code, tests, package configuration, CI workflow, main branch or platform-support claim is changed by this register.


### Contract temporal-provenance reconciliation — 2026-12-27

The analysis finding Contract now references `MarketTemporalProvenance` from the canonical `contracts/market_data.py` schema rather than reducing finding time to one optional interval. Each timestamp also retains an optional explicit `ambiguous_fold` value (`0` or `1`) so the Domain temporal owner can reject missing or inconsistent daylight-saving disambiguation rather than guessing. The new Contract tests verify field preservation only; they do not prove Domain conversion, validation or runtime consumption. The exact code baseline is `8f5f5549bde506d59e4798daec8d5ad59845f7aa` (tree `dba57ceaa5fb50cf807626a880bfc353954188eb`). GAP-ANA-03 and GAP-TEMP-01 remain OPEN.


### Contract-to-Domain mapping boundary decision — 2026-12-27

The existing `application/analysis_workflow.py` is assigned as the sole finding-DTO-to-Domain and Domain-pairwise-result-to-Contract translation boundary; it must preserve all canonical fields and rely on Domain constructors for semantic invariant validation, while explicitly rejecting unsupported interval closure. No separate production mapper module is authorized. `tests/unit/test_analysis_workflow.py` now contains 15 executable tests for finding-field preservation, fail-closed invalid inputs and pairwise outcome mapping; consumer integration remains unproven. `domain/analysis/finding.py` remains the canonical Domain model; neither it nor any other Domain module may import Contracts. `intelligence/analysis_engine.py` remains a coordinator and must not implement a competing conversion path. This is an ownership decision, not implementation evidence. GAP-ANA-03 remains OPEN.


### Contract-to-Domain mapping implementation evidence — 2026-12-27

The existing Application owner `application/analysis_workflow.py` now implements `to_domain_analysis_finding`. The mapping preserves all current Contract finding fields, including immutable identities/revisions, method and measure lineage, source/evidence references, instrument/timeframe scope, confidence metadata, completeness/field states, event/observation/ingestion timestamps, interval endpoint provenance and DST fold. Unsupported interval closure and invalid Literal values are rejected; Domain constructors validate temporal and finding invariants. `tests/unit/test_analysis_workflow.py` contains 15 executable tests, including pairwise Contract-result mapping and negative cases for scope mismatch, unsupported interval closure, ambiguous local time without fold, naive timestamps, timezone identity mismatch, non-finite confidence and missing temporal container. Exact code commit: `c19eeb3069592e5567d6fbfb624ed6ba69b1815e`; tree: `6178b6bfc0102caf47efea327fbb52b603021cd7`; CI run [52046369719](https://github.com/Mohammad8917/MetaTrader/actions/runs/52046369719) passed on Python 3.13/3.14/3.15. This closes only the isolated mapping implementation/test checkpoint. It does not prove a live specialist producer-to-Application-to-Domain consumer chain, Confluence behavior, independence validation or actual chart-analysis runtime. GAP-ANA-03 remains OPEN.


### Pairwise dependency result-contract hardening — reconciled 2026-12-27

The neutral `PairwiseDependencyOutcome` schema includes one `DependencyReasonEvidence` record per reason code. Each record carries supporting evidence references or explicit input-field paths; the separate `validation_evidence` field is reserved for method-pair independence validation. Structural checks reject missing/duplicate reason evidence, self-comparison, unsupported dispositions, dependent reasons marked independent, and independent dispositions without `INDEPENDENCE_VALIDATED` plus non-empty validation evidence.

**Final pair eligibility rule:** a pair is eligible for comparison only when both findings have exactly equal `TargetClaimIdentity` and `AnalysisScopeIdentity`, including all revisions. A target-claim or scope mismatch is excluded before pairwise assessment; it is not represented as a dependency reason or a `PairwiseDependencyOutcome`. The canonical comparison scope is the full `AnalysisScopeReference`, not separate untyped ID/revision strings.

The final reason vocabulary retains only `LINEAGE_DUPLICATE_IDENTITY` and `LINEAGE_PROVENANCE_INCONSISTENT` from the four codes considered during the intermediate design. `TARGET_CLAIM_MISMATCH` and `ANALYSIS_SCOPE_MISMATCH` are not part of the current Contract schema because mismatched pairs are not candidates. Every retained reason still requires its own evidence/input-path record; lineage support remains distinct from validation evidence.

Contract tests: 15 analysis and 9 market-data tests. Exact reviewed code baseline: commit `587e0d525003573d27c44b49b2e6af8a9ab47c77`. CI run [52047105845](https://github.com/Mohammad8917/MetaTrader/actions/runs/52047105845) completed successfully on Python 3.13, 3.14 and 3.15; all three jobs passed compilation, unit tests, contract tests and static architecture guards. This does not implement Domain confluence, graph validation or establish any method-pair independence. GAP-ANA-03 remains OPEN.


### Canonical Domain finding-invariant hardening — 2026-12-27

The canonical Domain model in `domain/analysis/finding.py` now validates its own observation-kind, provenance-completeness and field-state choices rather than relying solely on the Application Contract mapper. It rejects duplicate provenance field paths and duplicate missing-reason codes, unsupported/non-scalar method-parameter values, non-finite floating-point parameters, and Boolean/non-numeric confidence values. Four additional executable tests cover these invariants in `tests/unit/test_analysis_finding.py` (12 tests in that file after the change). Exact source commit: `e1fd5b6072b47aa12423f46e9c1f34273ccea91f`; test commit: `5acdd1fa862bcf45486876674f313224f05882f4`. CI run [52047682678](https://github.com/Mohammad8917/MetaTrader/actions/runs/52047682678) passed compilation, unit tests, contract tests and architecture guards on CPython 3.13, 3.14 and 3.15. This strengthens the canonical value boundary only; it does not implement lineage graph validation, Confluence or a producer/consumer analysis chain. GAP-ANA-03 remains OPEN.


### Confluence lineage-graph validation implementation checkpoint — 2026-12-27

The existing Domain owner `domain/analysis/confluence.py` now contains a pure structural validator for a caller-supplied Finding/Measure lineage snapshot. It checks exact identity/revision resolution, duplicate Finding identities, conflicting definitions for one Measure identity, dangling references when the caller attests closure, unresolved references when closure is incomplete, and directed cycles in both Finding-parent and Measure-upstream graphs. Traversal is iterative and does not rely on Python recursion depth.

The validator requires an explicit `closure_complete` Boolean. A false value emits `INCOMPLETE_GRAPH_SNAPSHOT`; absent references are then reported as unresolved, not dangling. This is a fail-closed classification of the supplied snapshot, but the Boolean is only a caller attestation and is not independent proof of completeness. A trusted snapshot-construction/closure proof remains an integration requirement.

The existing test owner `tests/unit/test_confluence.py` contains 15 executable test methods at commit `97b695bc7ed7450f125e06465c68ea31dcecec29` for clean graphs, duplicate identities, missing and revision-mismatched references, Finding and Measure cycles, shared versus conflicting Measure definitions, incomplete closure and strict input types. The source implementation is at commit `b36a231a0ba1a460fa6c3907880327576e749267`; the test file is at commit `97b695bc7ed7450f125e06465c68ea31dcecec29`; the current documentation checkpoint is `4169cc89280c8d225472978dc7f4d56acb63065f`. No workflow run or status check is currently returned for the documentation checkpoint, so test execution on the final branch HEAD is not confirmed.

This checkpoint implements graph-integrity validation only. It does not yet implement pairwise dependency classification, source/evidence/series-overlap rules, non-transitive pair assessment, stale/conflict handling, method-pair independence validation, Contract result mapping or analysis-engine consumption. It does not close GAP-ANA-03. No positive INDEPENDENT outcome is justified.


### Canonical Finding nested-input and duplicate-reference hardening — 2026-12-27

The canonical Domain model in `domain/analysis/finding.py` now checks every member of its typed tuple collections before field access and validates required nested value-object types. It rejects exact duplicate source-observation, evidence, source-record and input-series references; duplicate parent Finding identities; and duplicate Measure identities within one Finding. Duplicate checks compare complete immutable reference values, so distinct field-level references are not collapsed.

The existing test owner `tests/unit/test_analysis_finding.py` contains 16 executable test methods, including malformed nested members, malformed Finding members, duplicate parent/Measure references and duplicate exact provenance references. Exact source/test commit: `68fd1b555e545b5faca0d2a5ef61a84b8f6f5403`. CI run [52049279894](https://github.com/Mohammad8917/MetaTrader/actions/runs/52049279894) completed successfully across CPython 3.13, 3.14 and 3.15; all three jobs passed compilation, unit tests, contract tests and architecture guards.

This hardens Domain value construction only. It does not classify pairwise dependency, establish shared-source or series-overlap outcomes, integrate freshness/conflict status, validate method-pair independence, map Confluence results into Contracts or provide a live analysis-engine consumer. GAP-ANA-03 remains OPEN.


### Pairwise Confluence assessment implementation checkpoint — 2026-12-27

**Exact source/test baseline:** branch `feature/chart-architecture-foundation`; implementation commit `711ae474ca6dd8a28f5646f7fafcaf9b43fd9bec`; hardening commit `8f3d6391c5626004048c5a9613c6ba24c7ec40cf`.

- The existing `domain/analysis/confluence.py` now exposes a pure pairwise Domain assessment for findings with exactly equal `TargetClaimIdentity` and `AnalysisScopeIdentity`. Mismatched pairs return no assessment; the function does not manufacture a mismatch reason or pairwise Contract result.
- Positive `DEPENDENT` evidence is currently limited to shared source-observation identity (kind/ID/revision, independent of field-level reference), shared evidence-artifact identity (kind/ID/revision), exact shared immutable source-record identity, a resolved common Finding ancestor (including an ancestor relationship), a resolved shared Measure/upstream-Measure identity, or strict half-open interval overlap when the complete `PriceSeriesIdentity` is exactly equal.
- The pair is canonically ordered, so reversing the input order produces the same assessment. Pairwise comparisons remain non-transitive; no union-find or group-level inference is used.
- Missing parent references, unresolved Measure references, duplicate Finding identities, conflicting Measure definitions, revision mismatches and cycles do not become positive shared-derivation evidence. The assessment validates only the reachable ancestor closure of the compared pair so unrelated broken graph nodes do not contaminate an otherwise separate comparison.
- A shared but unresolved parent reference is not treated as a verified common ancestor. A same-identity Measure with conflicting definitions is not treated as verified shared derivation. Same-time intervals on different series, adjacent half-open intervals and disjoint intervals do not establish dependency or independence.
- The Domain result has only `dependent` and `unknown` dispositions. It cannot emit `INDEPENDENT`; method-pair validation evidence does not exist. Without positive shared-lineage evidence, `INDEPENDENCE_VALIDATION_INSUFFICIENT` is retained. No raw confidence is combined.
- `tests/unit/test_confluence.py` is now the existing dedicated test owner and contains 17 executable test methods covering pair symmetry/non-transitivity, shared primary origin, source records, parent ancestry, upstream measures, series overlap, adjacency, unrelated series, incomplete closure, scope exclusion and unresolved/conflicting lineage cases.
- Source/test commits `711ae474ca6dd8a28f5646f7fafcaf9b43fd9bec` and `8f3d6391c5626004048c5a9613c6ba24c7ec40cf` were exercised by CI runs [52057041103](https://github.com/Mohammad8917/MetaTrader/actions/runs/52057041103) and [52057157980](https://github.com/Mohammad8917/MetaTrader/actions/runs/52057157980). The latter completed successfully on CPython 3.13, 3.14 and 3.15, including compilation, unit tests, contract tests and static architecture guards.
- This is pairwise Domain policy evidence only. `COMMON_CAUSAL_INPUT` detection is not implemented; freshness and same-scope conflict producers are not connected; no Contract output mapper or `analysis_engine` consumer chain exists; caller closure attestation is not independently proven; no method-pair independence validation, empirical independence evidence, calibrated confidence aggregation or live MT5 chart-analysis chain is established.

GAP-ANA-03 remains **OPEN**. No pair can receive independent-contribution credit from this checkpoint.


### Application mapping of pairwise Confluence outcomes — 2026-12-27

The existing `application/analysis_workflow.py` now implements `to_contract_pairwise_dependency_outcome` alongside the existing finding DTO mapper. It accepts a Domain `PairwiseDependencyAssessment`, requires explicit non-empty comparison ID/revision and policy ID/version from Application context, and maps the exact finding revisions, target claim, instrument/timeframe scope, disposition, reason codes, per-reason evidence references and input-field paths into the existing `contracts/analysis.py` `PairwiseDependencyOutcome` schema.

The mapper does not decide dependence, invent comparison/policy identity, or create validation evidence. The current Domain assessment can emit only `dependent` or `unknown`; `validation_evidence` therefore remains empty. No `INDEPENDENT` outcome can be produced through this path.

The existing `tests/unit/test_analysis_workflow.py` now contains 15 executable tests. Three added cases verify dependent-result evidence preservation, unknown-result mapping without invented validation evidence, and rejection of missing policy identity. Source commit: `eacbc963aa0ec90e53687bbdb121e9d1eee754f6`; final test-fixture correction commit: `507484a537325b761cf71b476f44eb6f9ee538cd`. CI run [52057466187](https://github.com/Mohammad8917/MetaTrader/actions/runs/52057466187) passed compilation, unit tests, contract tests and static architecture guards on CPython 3.13, 3.14 and 3.15.

This closes only the isolated Application mapping behavior. No analysis-engine consumer chain, authoritative graph-closure construction, freshness/conflict integration, common-causal-input detection, method-pair independence validation, empirical independence proof, or end-to-end visual-only MT5 analysis is established. GAP-ANA-03 remains **OPEN**.


### Deterministic market-data freshness implementation checkpoint — 2026-12-27

The existing `domain/market_data/data_freshness.py` now implements a pure freshness policy over explicit `SourceTimestamp` values, a caller-supplied reference timestamp and a versioned `FreshnessPolicy`. Both thresholds are mandatory inputs; no universal quote/candle age is invented.

- Exact classification boundaries are: age ≤ `current_limit` is `current`; `current_limit` < age ≤ `expiry_limit` is `stale`; age > `expiry_limit` is `expired`. Missing or future observation timestamps produce `unknown`, not current.
- The assessment preserves the observed and reference `SourceTimestamp` values, signed age, policy ID/version, status and machine-readable reason. It reuses `domain/market_data/temporal.py` `age_at`; it does not duplicate timestamp normalization, access the system clock, poll, acquire data or interpret sessions.
- `FreshnessPolicy` rejects blank policy identity, non-`timedelta` thresholds, negative limits and expiry limits below current limits. `FreshnessAssessment` rejects manually constructed status/reason/age combinations that contradict its inputs.
- The existing test owner `tests/unit/test_market_data_freshness.py` now contains 11 executable tests for exact threshold boundaries, stale/expired transitions, missing/future timestamps, deterministic explicit-reference evaluation, invalid policies and inconsistent result construction.
- Source/test commit: `ceb4d5e8eb1f495f87b2a7ff3b29b9cb0b993344`. CI run [52057734849](https://github.com/Mohammad8917/MetaTrader/actions/runs/52057734849) passed compilation, unit tests, contract tests and static architecture guards on CPython 3.13, 3.14 and 3.15.

This closes only the isolated freshness-classification implementation. Freshness results are not yet supplied to Confluence and do not yet emit the ANA-03 `INPUT_STALE` reason; no stale eligibility integration is claimed. GAP-ANA-03 and GAP-TEMP-01 remain **OPEN**.


### Freshness evidence passed into pairwise Confluence — 2026-12-27

The existing `assess_pairwise_dependency` accepts optional, explicit per-finding `FreshnessAssessment` values from the existing `domain/market_data/data_freshness.py` owner. Each entry is keyed by the exact immutable `FindingIdentity`; duplicate entries and entries for unrelated findings are rejected.

- A `stale` or `expired` assessment adds `INPUT_STALE` with per-reason evidence paths preserving the finding reference, status/reason, observed/reference timestamps and freshness policy ID/version.
- An `unknown` freshness result is preserved in the `INDEPENDENCE_VALIDATION_INSUFFICIENT` evidence paths. It is not converted into `current`.
- A `current` assessment does not establish method independence and does not create an `INDEPENDENT` disposition. No assessment supplied for a finding is not treated as proof that the input is current.
- The existing Application mapper carries `INPUT_STALE` and its reason evidence into the existing pairwise Contract without changing the Domain disposition. The workflow test owner now has 16 executable tests; the Confluence test owner now has 21.
- Pairwise freshness integration source commit: `6479293ca6c3a9f7317a46d54b5f851e1abf6dce`; evidence/test hardening commit: `627646d8d04376736dc9281efb841cb914ca894d`; Contract mapping test commit: `fdcb71391d5d4cfb1d11711d0cc9dfbf2f6dcc69`. CI run [52058013773](https://github.com/Mohammad8917/MetaTrader/actions/runs/52058013773) passed all three Python 3.13/3.14/3.15 jobs, including compilation, unit tests, contract tests and static architecture guards.

This is caller-supplied freshness evidence only; it does not prove that the source timestamp itself is truthful or that every finding has a freshness assessment. No freshness producer/adapter, clock acquisition or live market-data path is introduced.

### Typed assertion model and conservative same-scope conflict classification

The canonical Contract and Domain Finding models now carry an optional typed `FindingAssertion` with versioned proposition identity, explicit stance, tagged categorical/Boolean/numeric/numeric-range values, evidence references and an optional exact half-open reference interval. The Application mapper preserves these fields without introducing Contract imports into Domain.

The existing pure Domain owner `analysis_conflicts.py` now implements `assess_same_scope_conflict`. It returns no comparison for mismatched target claim, instrument/timeframe scope or proposition identity. A candidate remains unresolved unless its assertion prerequisites are satisfied **and** the producing method is bound to an approved immutable implementation. Current Finding/MethodReference data carries declared method metadata only, so exact equality of method identity and parameters is not sufficient; until producer-to-implementation provenance is implemented, every in-scope same-proposition pair remains unresolved with `METHOD_COMPARISON_UNVALIDATED`.

- Opposing `supports`/`contradicts` stances with all prerequisites satisfied produce `conflict`; identical decisive stance/value produces `consistent`.
- Missing assertions/evidence/intervals, interval mismatch, stale/unknown/missing freshness, non-decisive stances, incompatible values or unvalidated method differences remain `unresolved`.
- Numeric values use exact typed equality only. No tolerance, rounding, unit conversion, overlapping-range interpretation or cross-method compatibility is inferred.
- The classifier is invoked by Domain Confluence for exact target/scope pairs, and its unresolved/conflict reason is preserved through the existing Application mapper and Contract. Proposition mismatches are excluded from this classifier rather than treated as unresolved conflicts. Multi-timeframe reconciliation remains separate and open.

The existing test owners now contain 20 Domain Finding tests, 18 Application mapping tests and 14 executable same-scope conflict tests. CI run [52058759845](https://github.com/Mohammad8917/MetaTrader/actions/runs/52058759845) passed CPython 3.13, 3.14 and 3.15, including compilation, unit tests, contract tests and architecture guards for the classifier/test commit. Assertion-schema CI run [52058501805](https://github.com/Mohammad8917/MetaTrader/actions/runs/52058501805) passed the same three Python versions.

**Still open:** no authoritative source timestamp trust/acquisition; freshness is caller-supplied; no method-compatibility registry; no numeric comparator semantics; no timeframe reconciliation integration; no analysis-engine consumer chain or end-to-end visual-only MT5 analysis. GAP-ANA-03 remains **OPEN**.


### Pairwise freshness evidence hardening — 2026-12-27

Unknown freshness provenance must remain visible even when the pair is already positively classified as `DEPENDENT`. Dependence and freshness sufficiency are separate facts; one must not erase the other.

- If either compared finding has an explicit freshness assessment with status `unknown`, the result preserves that assessment's exact reason code in the `INDEPENDENCE_VALIDATION_INSUFFICIENT` evidence paths even when another reason already establishes `DEPENDENT`.
- Stale/expired evidence continues to produce `INPUT_STALE`; current freshness never creates independence evidence.
- The existing `tests/unit/test_confluence.py` now contains 22 executable methods, including the dependent-pair/unknown-freshness case.
- Hardening commit: `8e2348ad90bc9a51deb2ffd900f72bb804eaf8f8`. CI run [52058127302](https://github.com/Mohammad8917/MetaTrader/actions/runs/52058127302) passed all three Python 3.13/3.14/3.15 jobs, including compilation, unit tests, contract tests and architecture guards.

The caller still controls which freshness assessments are supplied. Missing assessments are not evidence of current data, and no source timestamp trust or real-time acquisition is established.


### Same-scope conflict gating in pairwise Confluence — 2026-12-27

The existing Domain Confluence pairwise assessment now invokes the isolated same-scope assertion classifier for findings whose versioned target claim and complete instrument/timeframe scope match. Opposing stances and unresolved assertion comparisons are preserved as `SAME_SCOPE_CONFLICT_UNRESOLVED` with per-reason evidence and input-field paths; they cannot receive independent-contribution credit. The existing Application mapper preserves the new reason through the Contract DTO, while `validation_evidence` remains empty because no method-pair independence validation has been established.

A consistent assertion comparison removes only the conflict blocker; it does not establish independence. Missing assertion or freshness data remains unresolved. Numeric tolerances, unit conversion and cross-method compatibility are not inferred. Integration commit: `e95d88d9dbf187a2f37bbd16ec55695bdc7331a4`.

The first integration CI run [52059071010](https://github.com/Mohammad8917/MetaTrader/actions/runs/52059071010) failed because an Application test still asserted the pre-integration reason-code tuple. The expectation was corrected; subsequent CI run [52059333848](https://github.com/Mohammad8917/MetaTrader/actions/runs/52059333848) passed all three Python 3.13/3.14/3.15 jobs. The failed run remains recorded as historical evidence.

**Still open:** authoritative freshness acquisition/trust; mandatory freshness coverage; method-pair compatibility validation; numeric comparator semantics; timeframe reconciliation; analysis-engine consumer chain; end-to-end visual-only MT5 analysis. GAP-ANA-03 remains **OPEN**.


### Same-scope conflict assessment value invariants — 2026-12-27

The Domain result object now enforces a closed reason-code set and coherent status/reason combinations: `conflict` is reserved for opposing assertion stances, `consistent` for aligned assertions, and all other reasons require `unresolved`. It also requires canonical finding identity order, non-empty input-field provenance, and explicit evidence references for decisive conflict/consistent outcomes. Reversed input order is tested for deterministic symmetry. This hardening does not expand method compatibility or numeric comparison semantics.

Parent baseline: `e9a51698f386d3e6dbe030cc9896bfe6025085b7`. This checkpoint was subsequently validated on the hardened baseline by CI run [52059333848](https://github.com/Mohammad8917/MetaTrader/actions/runs/52059333848), successful on Python 3.13, 3.14 and 3.15. GAP-ANA-03 remains **OPEN**.


### Proposition identity boundary correction — 2026-12-27

A pair with the same target-claim and instrument/timeframe scope but a different proposition identity or revision is outside the same-proposition comparison domain. The classifier returns `None` for this case; it does not manufacture an unresolved conflict assessment or add a Confluence conflict blocker. The existing reconciliation test now verifies this exclusion. This aligns runtime behavior with the classifier's documented boundary and the responsibility register. It does not imply that different propositions are consistent or independent.

The prior value-object hardening commit `fa6e4520fd4f91ef7134c9b8df2509047e90e1c2` was independently validated by CI run [52059333848](https://github.com/Mohammad8917/MetaTrader/actions/runs/52059333848), with all CPython 3.13, 3.14 and 3.15 jobs successful. The proposition-boundary correction and its Confluence consumer regression test subsequently passed CI run [52059766328](https://github.com/Mohammad8917/MetaTrader/actions/runs/52059766328) on Python 3.13, 3.14 and 3.15. GAP-ANA-03 remains **OPEN**.


The existing Confluence test owner now also proves the consumer-level boundary: two findings with the same target claim/scope but different proposition identities do not emit `SAME_SCOPE_CONFLICT_UNRESOLVED`. Their pairwise disposition remains `unknown`; the test does not infer consistency or independence. CI run [52059766328](https://github.com/Mohammad8917/MetaTrader/actions/runs/52059766328) passed all three Python 3.13/3.14/3.15 jobs, including compilation, unit tests, contract tests and architecture guards for the classifier-boundary correction.


### Type-sensitive method parameter identity — 2026-12-27

The same-scope conflict classifier no longer relies on Python dataclass equality alone for method parameters. It compares method ID, version, family, declared parameter order, parameter names and units, and requires exact scalar runtime type plus value equality. This prevents Python cross-type numeric equality (for example True == 1 and 1 == 1.0) from treating distinct parameter configurations as the same method identity. A type mismatch remains METHOD_COMPARISON_UNVALIDATED and therefore unresolved; no cross-method compatibility is inferred. Existing tests cover both cross-type pairs and an exact typed match. This does not establish method implementation provenance or empirical compatibility. GAP-ANA-03 remains OPEN.


The first CI run for the type-sensitive method comparison (run [52060151455](https://github.com/Mohammad8917/MetaTrader/actions/runs/52060151455)) exposed a test-fixture error: the exact-typed control case used two supporting stances while asserting a conflict. The production comparison passed compilation; the test's expected outcome was invalid. The fixture was corrected to use opposing stances while retaining identical typed method parameters. The failed run is retained as historical evidence. The corrected branch passed CI run [52060212218](https://github.com/Mohammad8917/MetaTrader/actions/runs/52060212218) on Python 3.13, 3.14 and 3.15.


### Method implementation provenance and declared identity boundary — 2026-12-27

The current Contract `MethodReference` and Domain `MethodIdentity` carry only a caller-declared method ID, version string, family and inspectable parameter values. The Application mapper preserves those fields; it does not resolve them to an approved method definition or prove which executable implementation produced a finding. Exact, type-sensitive equality of these fields therefore proves equality of declarations only. It does **not** prove that the underlying algorithm, source artifact, runtime build, dependency set or execution configuration was identical or reviewed.

This is a distinct unresolved provenance gap, not a reason to add an unverified digest field or a second method registry. A digest by itself is insufficient: it must be bound to an immutable, reviewable method definition and the exact implementation artifact/build that produced the finding. No such authoritative method-definition/artifact binding or executable specialist-method inventory has been established at this checkpoint.

**Required fail-closed interpretation until closure:**

- Treat `method_id`, `method_version`, `method_family` and parameter equality as declared metadata identity only.
- Do not claim implementation authenticity, algorithm equivalence, scientific validity, cross-method compatibility or method-pair independence from those strings and values.
- A same-scope comparison that requires proof of method equivalence must remain unresolved when the producing implementation cannot be independently bound to an approved immutable method definition.
- Do not emit positive `INDEPENDENT` or use a declared method match as `validation_evidence`. The current Domain Confluence path already emits only `dependent` or `unknown`; that restriction remains mandatory.
- Before adding provenance fields or a registry, establish the canonical method-definition owner, implementation artifact lifecycle, version immutability rules, parameter-schema ownership, producer-to-finding binding and independent verification procedure. Reuse the existing finding/Contract/Application ownership boundaries; do not create a parallel registry or duplicate method catalogue.
- Acceptance requires a traceable method definition and exact implementation artifact/build reference, deterministic parameter serialization, tamper/change detection, producer binding for each finding, reviewed method-specific reference vectors, and tests proving that missing, mismatched, mutable or unverifiable bindings fail closed.

**Current code-review caveat:** the isolated same-scope conflict classifier's exact method-field comparison is not an authenticity check. Its `conflict`/`consistent` assessments must not be represented as proof that the same executable algorithm produced both findings. This limitation requires explicit handling before the classifier can support an authoritative analytical acceptance claim.

**Status:** implementation provenance is **UNPROVEN**; method compatibility and empirical method-pair independence remain **UNPROVEN**; GAP-ANA-03 remains **OPEN**. No production schema, method registry, new module or new test owner is authorized by this record.


### Runtime fail-closed enforcement for missing method provenance — 2026-12-27

A code-level gap was found after the method-provenance boundary was documented: the same-scope classifier still emitted decisive `conflict` or `consistent` assessments when caller-declared method IDs, versions, families and parameters matched. Domain Confluence consumed those results, allowing a declaration-only match to add or remove the same-scope conflict blocker despite the absence of an implementation binding.

The existing classifier has now been made fail-closed:

- It still rejects out-of-scope target/scope/proposition pairs as before.
- It still validates assertion presence, exact reference interval, evidence presence, supplied freshness, decisive stance and typed value compatibility. Specific missing/stale/unknown/incompatible prerequisites retain their own unresolved reason codes.
- When those prerequisites pass, the classifier now returns `unresolved / METHOD_COMPARISON_UNVALIDATED` because no producer-to-approved-implementation binding exists. This applies even when all declared method fields and parameter types match exactly.
- Domain Confluence therefore preserves `SAME_SCOPE_CONFLICT_UNRESOLVED` for both opposing and aligned same-scope assertions until method provenance can be established. Neither conflict nor consistency is asserted from unverified method metadata.
- Existing test owners were updated to prove that opposing assertions, aligned assertions, cross-type parameters and exact-typed parameters all remain unresolved without implementation provenance. The Confluence consumer test proves that aligned assertions cannot silently remove the blocker.
- No new Contract field, method registry, production module, Port or test owner was added. The existing Finding, Contract and Application boundaries remain unchanged.

This is deliberately conservative and temporarily disables decisive same-scope conflict/consistency classification. Re-enabling it requires the provenance acceptance criteria in the preceding section, not merely a matching method ID/version or an unbound digest. GAP-ANA-03 remains **OPEN**.


### Method provenance implementation sequencing gate — 2026-12-27

A repository read-back of the existing analysis owners confirms that method provenance cannot yet be implemented as a meaningful producer-to-artifact binding because the specialist producers and top-level runtime consumer are not implemented. This is not merely an absent metadata field:

- The inspected specialist owners `market_structure.py`, `trend_analysis.py`, `market_bias.py`, `momentum.py`, `volatility.py`, `price_action.py`, `chart_patterns.py`, `support_resistance.py`, `supply_demand.py`, `liquidity.py` and `entry_exit_levels.py` contain no executable functions or classes at this checkpoint; they are empty or documentation-only.
- `intelligence/analysis_engine.py` contains an acceptance-oriented module docstring but no executable coordinator, functions or classes.
- `domain/analysis/finding.py` is the canonical value model; it does not implement specialist algorithms or identify an executable producer.
- `contracts/analysis.py` and `application/analysis_workflow.py` define and map metadata, but the mapping operation is not evidence that a specialist algorithm actually ran.

The sequencing dependency is therefore:

1. Close the relevant part of GAP-ANA-01 by implementing a specific specialist algorithm in its already assigned owner, with exact inputs/units, parameters, formula/predicates, boundary and missing/stale behavior, limitations and independent hand-calculated reference vectors.
2. Establish the actual producer path that invokes that implementation and creates a canonical Finding from validated, provenance-bearing inputs.
3. Only then define the smallest canonical producer-to-method-definition/artifact binding needed to prove which reviewed implementation and build produced that Finding. Keep method definition ownership with the existing specialist owner or an explicitly approved existing canonical owner; do not create a speculative parallel registry.
4. Verify immutable version-to-artifact mapping, parameter schema/serialization, dependency/build identity, tamper/change detection and fail-closed behavior with executable tests and independent reference evidence.
5. Re-enable decisive same-scope conflict/consistency classification only after the binding is present and validated for both compared findings.

Until these prerequisites exist, a digest, version string, Docstring, empty owner module, Contract mapper or synthetic unit-test fixture cannot establish implementation provenance. The runtime classifier must remain `unresolved / METHOD_COMPARISON_UNVALIDATED` for otherwise eligible same-scope assertions. This gate does not authorize implementation of all specialists at once or creation of a new method registry.

**Status:** specialist analytical implementation coverage is **UNPROVEN / NOT IMPLEMENTED** for the inspected owners; producer-to-method provenance is **UNPROVEN**; GAP-ANA-01 and GAP-ANA-03 remain **OPEN**.
