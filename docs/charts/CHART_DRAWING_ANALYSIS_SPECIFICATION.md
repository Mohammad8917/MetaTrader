# Chart, Drawing and Analysis — Detailed Specification Gap Register

- Project: MetaTrader
- Document version: 1.3.1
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
| GAP-VIS-01 | Frame payload and observation boundary | `contracts/visual_frame.py` (approved future), `ports/visual_observation_port.py` (approved future), capture adapters, `application/market_observation.py` | Define the payload representation and ownership model; immutability and copy count; exact pixel-layout metadata; lifetime/release behavior; cancellation and partial-failure semantics; per-platform maximum dimensions, stride, bytes and concurrent-frame budgets. Metadata alone does not settle payload semantics. | Reviewed payload decision; exact named-platform resource profile; contract and adapter tests for immutability, length/layout, cancellation, failure, concurrency and bounded memory; Windows adapter evidence; separate Android decision/evidence before any Android claim. | IN REVIEW |
| GAP-VIS-02 | Visual detector quality and confidence | Existing `adapters/vision/*` owners; `contracts/vision_observations.py` (approved future); `application/market_observation.py` | Per-observation-family confidence meaning, detector evaluation method, ambiguity/abstention rules and accepted operating envelope across actual supported client builds, themes, chart types, zoom, DPI, overlays and clipping. Do not invent a universal threshold. | Versioned labelled fixtures; per-detector precision/recall or suitable metrics; false-positive/negative analysis; calibration evidence; drift and known-limitations record; thresholds selected from validation data. | OPEN |
| GAP-VIS-03 | Chart evidence extraction completeness | Existing chart/candle/axis/layout/text/volume Vision owners and observation contracts | Define a field-level evidence inventory and distinguish directly legible observations, geometry-derived estimates and downstream analytical hypotheses. Specify per-field provenance, coordinate space, uncertainty, visibility/quality states, cross-detector conflict handling and unsupported chart-mode behavior. | Labelled screenshot/frame corpus across named builds, themes, DPI, zoom, scroll and chart layouts; per-field metrics and error bounds; direct-text versus geometry-derived reference cases; clipping/occlusion/partial-candle/conflict fixtures; provenance and abstention tests. | IN REVIEW |
| GAP-GEO-01 | Price/time calibration model | `domain/charts/geometry/scale.py`, `calibration.py`, `calibration_quality.py`, `transform.py`; Vision axis readers | Specify separate price and horizontal-time mappings, supported scale models, anchor admissibility/sufficiency, fitting and outlier policy, residual/coverage/uncertainty model, coordinate-space composition, tick precision, out-of-domain behavior and calibration invalidation. Do not assume elapsed time is globally linear across chart bars or market-session gaps. | Reviewed mathematical model; deterministic anchor/reference fixtures; round-trip/property and degenerate-case tests; empirically measured per-axis error bounds on named terminal configurations; session-gap, reversed/log-scale and stale-calibration rejection evidence. | IN REVIEW |
| GAP-DRAW-01 | Per-build, per-operation drawing capability | `contracts/drawing_capabilities.py` (approved future), `adapters/metatrader/analytical_tool_adapter.py`, `interaction/tool_selector.py`; source evidence from Vision/Interaction owners | Define one matrix row per canonical tool × exact platform/client edition/build × relevant UI/chart mode × operation (`create`, `select`, `edit`, `delete`). Record shared prerequisites (visible availability, canonical UI mapping and activation) separately from each operation's result. The adapter is the sole aggregator/disposition owner; `tool_selector.py` only consumes current SUPPORTED records. | Complete catalog reconciliation; exact profile and operation evidence; independent read-back appropriate to each operation; explicit preconditions and negative evidence; no missing row defaults to support; unsupported/unverified operations fail closed. | IN REVIEW |
| GAP-DRAW-02 | Tool geometry and static drawing properties | Existing family owners under `domain/charts/drawing/*`, canonical `specifications.py` and catalogue | For each canonical tool: anchor count/role/order; coordinate semantics; construction/extension and degeneracy rules; tick quantization; static style/property schema/defaults; geometric snapping semantics. Modifier keys, click order, activation, editability and lifecycle operations are excluded and belong to DRAW-03/DRAW-01/LIFE-01 respectively. | One reviewed specification per canonical tool/family; deterministic geometry/property tests; no duplicated formulas; explicit unsupported/not-applicable geometry/property decisions. | OPEN |
| GAP-DRAW-03 | Visual tool-interaction sequencing | `interaction/toolbar_navigation.py`, `drawing_interactor.py`, `action_sequence.py`, `visual_controller.py`, input Port and platform input adapters | Specify only UI mechanics: toolbar activation sub-sequence, ordered pointer/key actions for each anchor, modifier-key timing, completion/cancel behavior, focus/modal failure states, deadlines and held-input release. `toolbar_navigation.py` builds activation steps; `drawing_interactor.py` assembles the full sequence; `action_sequence.py` represents it; `visual_controller.py` alone executes it. Tool suitability, capability truth and geometry are excluded. | Per-build traces/fixtures; deterministic sequence tests for order, modifier timing, cancellation, focus loss, partial dispatch and release; receipt tests; independent chart observation remains a separate verification step. | OPEN |
| GAP-DRAW-04 | Market-aware semantic drawing-tool choice | `domain/charts/drawing/planning.py` (sole semantic choice owner), existing regime/finding inputs, canonical `specifications.py` and catalog; runtime availability is supplied separately by DRAW-01 | Define a versioned decision matrix mapping validated regime/context plus finding type/status/evidence quality/timeframe to eligible canonical drawing-tool IDs, ranking/tie-breaks, exclusions, prerequisites, no-draw and abstention outcomes. Do not include analytical-method eligibility or UI/build capability selection. The plan must retain the finding/evidence lineage and rationale. | Complete matrix over approved context/finding/tool families; deterministic positive/negative/ambiguous/tie/no-draw tests; stale/conflicting/insufficient evidence tests; prove no unverified tool is substituted after semantic choice. | OPEN |
| GAP-LIFE-01 | Object identity, matching, ownership and lifecycle safety | Existing Domain owners `object_detection.py`, `duplicate_detection.py`, `matching.py`, `ownership.py`, `object_lifecycle.py`, `object_update.py`, `object_deletion.py`, `reconciliation.py` and `drawing_verification.py` | Specify normalization/identity evidence, duplicate grouping, matching cost/tolerances, ambiguity boundaries, ownership proof, legal lifecycle transitions and property-specific semantic/geometric verification tolerances. Exclude UI operation availability (DRAW-01), geometry construction (DRAW-02) and UI action sequencing (DRAW-03). | Labelled object fixtures; deterministic positive/negative/ambiguous cases; justified tolerances; tests that unknown/user-owned objects cannot be mutated/deleted and ambiguous matches cannot authorize destructive actions. | OPEN |
| GAP-ANA-01 | Specialist analysis methods | Existing owners in `domain/analysis/*` listed under Domain analysis ownership in the Register | For each existing specialist: select and version the exact method variant; define formula/predicates, inputs/units, parameters/lookbacks, minimum sample and continuity, warm-up, boundary/equality handling, missing-data behavior, invalidation, output semantics and known limitations. Responsibility descriptions are not algorithm specifications. | A method specification tied to its existing owner; hand-calculated reference vectors; positive/negative/boundary/missing/conflicting cases; deterministic numerical/property tests; independent review of method assumptions. | OPEN |
| GAP-ANA-02 | Indicator/derived-measure scope | Existing specialist analysis owners in `domain/analysis/*`; `contracts/analysis.py` for boundary findings | Bounded approved inventory of indicators/derived measures and exact formula/source reference, input series, parameters, units, warm-up, smoothing, numerical stability, missing-value policy and non-duplication owner. No unbounded indicator catalogue and no duplicate formula in multiple modules. | Approved inventory mapped to one owner per formula; independent reference vectors; deterministic numerical tests; documented exclusions and versioning. | OPEN |
| GAP-ANA-03 | Confidence, evidence and abstention calibration | Specialist analysis owners; `contracts/analysis.py`; `intelligence/analysis_engine.py` | Per-finding-family meaning of confidence/uncertainty, evidence sufficiency and provisional/confirmed/contradictory states; threshold selection; correlated-evidence handling and abstention behavior. Do not compare raw scores across unrelated methods. | Versioned labelled validation sets; calibration and false-positive/negative trade-offs; test vectors for insufficient/contradictory evidence; evidence lineage tests. | OPEN |
| GAP-ANA-04 | Multi-timeframe method parameters | `multi_timeframe.py`, `multi_timeframe_alignment.py`, `timeframe_reconciliation.py`, `intelligence/timeframe_analyzer.py` | Exact alignment window and candle-closure rules, partial/missing interval treatment, freshness acceptance inputs, aggregation completeness and agreement/divergence classification boundaries. Existing ownership split must remain unchanged. | Deterministic fixtures with asynchronous/missing/partial windows, daylight-saving and boundary cases; tests proving no implicit timeframe winner or hidden data acquisition. | OPEN |
| GAP-ANA-05 | Market-condition/regime classification | `domain/market_state/market_regime.py` (sole final classifier), specialist owners in `domain/analysis/*` (source findings only), `market_snapshot.py` (aggregation only), `intelligence/analysis_engine.py` (coordination only) | Specify a multi-dimensional, time-bounded regime model from validated specialist findings: trend/range, volatility level and compression/expansion, structural phase/transition, data quality/freshness and uncertainty. Define rule/statistical variant, feature lineage, windows, thresholds, confirmation delay, hysteresis, transition/unknown states, invalidation and abstention. Specialists must not compute the final regime; snapshot must not reclassify. | Hand-calculated reference cases; labelled and time-separated validation/test sets; transition/noisy-boundary/stale/missing/ambiguous fixtures; per-state confusion/error metrics and calibration; leakage controls; reproducible tests and documented method decision. | OPEN |
| GAP-ANA-06 | Analytical method coverage, eligibility and orchestration | Existing specialist owners in `domain/analysis/*`, analysis contracts and `intelligence/analysis_engine.py` | Define required analysis coverage, evidence/timeframe eligibility, dependencies and execution order for each specialist, partial-result behavior, duplicate/correlated evidence controls, finding lineage and abstention/not-applicable conditions. This gap owns analytical-method eligibility/order only. It does not own final regime classification (ANA-05) or drawing-tool choice (DRAW-04). | Coverage matrix mapped to one existing specialist owner and test per method; reference vectors and negative/boundary cases; correlation/conflict/partial-evidence tests; end-to-end traceability; independent omission/overlap review. | OPEN |
| GAP-INT-01 | Analysis-to-annotation mapping | Existing `application/analysis_workflow.py`, `application/drawing_workflow.py`, drawing planner and annotation policy owner if already present | Exact eligibility rules mapping each finding type/status to an optional drawing intent; anchor derivation; label/disclaimer; stale/invalidated finding handling; human-confirmation requirements. No finding may automatically imply a drawing by existence alone. | Mapping table and policy tests for confirmed/provisional/conflicting/stale/insufficient findings; traceability from finding to drawing and source evidence; tests that updates do not silently mutate existing drawings. | OPEN |
| GAP-ACC-01 | Capability-level acceptance evidence | Existing test owners in the Register; no new test paths implied | For every gap above, define the exact fixture/test-vector version, commands, environment, target build, expected result and evidence artifact. Distinguish specified, implemented, unit-tested, contract-tested, integration-verified and accepted. | Reproducible evidence indexed by requirement ID and commit; real-platform evidence for every claimed client/build; explicit unsupported status where evidence is absent. | OPEN |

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

Keep these spaces explicit and typed: captured-image pixels; captured-screen pixels; chart-viewport-local pixels; continuous horizontal `CHART_SLOT` coordinates; timestamp/time; and price. `BAR_INDEX` is a discrete identity/index scoped to one validated ordered series and frame, not a continuous coordinate and not interchangeable with `CHART_SLOT` or `TIME`. Image-local-to-screen mapping remains the Vision coordinate mapper's responsibility. The Domain geometry pipeline validates the viewport and scale, solves calibration, evaluates calibration quality, and only then applies forward/inverse transforms. No module may collapse these stages.

A calibration record must be bound to the exact target/chart identity, source frame ID, viewport identity/version, axis observations, scale mode, coordinate origin/orientation and the transformation inputs used to solve it. Pixels from different frames, panes, crops, display origins or target windows must never be combined as if they shared one coordinate system.

**Price-axis model**

- For a verified linear price axis, the candidate mapping is affine in the vertical pixel coordinate: (p(y)=a y+b). The sign of (a) is determined from observed tick ordering and pixel orientation; do not assume that higher prices always correspond to a particular numeric pixel direction.
- For a verified logarithmic axis, fit the affine mapping in log-price space: (ln(p(y))=a y+b), then invert it for price. All anchor prices must be positive and the supported logarithm/base convention must be explicit. Non-positive values, mixed modes or unrecognized scales invalidate this model.
- Reversed axes are handled by the observed mapping direction, not by a separate guessed formula. Percentage, indexed, custom or otherwise unrecognized scale modes remain unsupported until separately specified and validated.
- Only price labels with accepted direct-text evidence and corresponding axis pixel positions from the same frame/region may be calibration anchors. Candle pixels or a visually estimated level cannot be used as an authoritative price anchor.
- Preserve the unrounded estimate and its error bound. Tick quantization is permitted only when a valid tick-size source and units are explicitly available and provenance-bound. If tick size/precision is unknown, do not invent decimals or snap a drawing anchor to a guessed tick.

**Horizontal time model**

- Do not use a single affine mapping from horizontal pixels to Unix time across the entire chart by default. MT5 chart bars may be evenly spaced by bar slot while their elapsed timestamps are irregular because of weekends, sessions, holidays, missing bars or timeframe boundaries.
- Model the geometric mapping from viewport x-coordinate to continuous `CHART_SLOT` separately from the mapping from slot to timestamp. A `BAR_INDEX` may identify an observed candle only within its source series/frame and must not be inferred as a globally stable coordinate. Timestamp mapping must use accepted visible time-axis labels and other approved visual anchors, with explicit piecewise segments where required.
- A segment must be monotone and must identify its observed anchor interval and uncertainty. Do not interpolate or extrapolate through a detected session gap, missing interval, ambiguous label or unsupported chart mode unless a separately validated rule defines that case.
- A horizontal pixel may be mapped to an exact timestamp only when the visual evidence and validated mapping justify that precision. Otherwise return an interval/estimate with an error bound or an unresolved result; do not manufacture candle timestamps from a nominal timeframe alone.

**Anchor admissibility and fitting**

- Price and time anchors must each carry frame, viewport, axis-region, raw-label, normalized-value, pixel-position and detector-version provenance. Reject anchors with ambiguous text, clipped labels, conflicting candidates, invalid units, duplicate positions, non-finite values or mismatched frames.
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

- Resolve the highest-risk open gap first: visual payload/provenance, geometry calibration, build-specific tool capability, then drawing semantics and analysis methods.
- Work only within existing owners and test paths. If ownership is genuinely missing, first update the File Responsibility Register with evidence and a non-duplicative decision; do not create a placeholder.
- Update this register and the affected owner/test references atomically when a gap is specified. Re-read all affected documents after each change.
- A gap becomes VERIFIED only after the executable and relevant real-platform evidence is independently reproduced on the recorded commit.
- If the branch HEAD changes during a review, stop and re-baseline before further edits.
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

At version 1.3.0, the three critical product requirements remain binding. The consolidated register contains 17 unique gap IDs: 4 are IN REVIEW and 13 are OPEN; no gap is SPECIFIED or VERIFIED by this document update. The ownership crosswalk has been narrowed: ANA-05 owns final regime classification, ANA-06 owns analytical coverage/eligibility/orchestration, DRAW-04 owns semantic drawing-tool choice only, DRAW-01 owns per-build/per-operation capability evidence, DRAW-02 owns geometry/static properties, DRAW-03 owns UI sequencing, LIFE-01 owns object identity/lifecycle, VIS-01 owns the immutable frame payload design, and GEO-01 distinguishes chart-slot from bar identity and timestamp. These are specification/ownership decisions only. No algorithm, implementation, executable test, real-client capability or runtime drawing accuracy is thereby proven. The project is not 100% complete or accepted.

No source code, tests, package configuration, CI workflow, main branch or platform-support claim is changed by this register.
