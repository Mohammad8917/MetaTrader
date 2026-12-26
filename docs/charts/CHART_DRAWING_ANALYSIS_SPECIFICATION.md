# Chart, Drawing and Analysis — Detailed Specification Gap Register

- Project: MetaTrader
- Document version: 1.2.0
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
| GAP-DRAW-01 | Per-build drawing-tool capability | `domain/charts/drawing/drawing_tool_catalog.py`, `domain/charts/drawing/specifications.py`, `adapters/metatrader/analytical_tool_adapter.py`, `interaction/tool_selector.py` | Define a complete per-canonical-tool/per-client-build capability disposition, separating domain catalog membership, visible UI availability, activation, object-class creation and independent read-back. Record exact platform scope, localized UI mapping, preconditions and evidence. Do not infer parity or support from catalog membership or vendor documentation alone. | Complete matrix reconciled against every canonical catalog ID; named build/environment evidence; visible UI activation and object-class read-back for each SUPPORTED row; explicit reasons/evidence for UNSUPPORTED and NOT APPLICABLE; no unsupported or UNVERIFIED tool can be selected. | IN REVIEW |
| GAP-DRAW-02 | Tool-specific geometry and properties | Existing family owners under `domain/charts/drawing/*`, canonical `specifications.py` and catalogue | For every existing family owner: exact anchor count/role/order; coordinate semantics; construction and extension rules; degeneracy/ordering constraints; tick quantization; style/property options and defaults; snapping/modifiers; editable/selectable/deletable behavior. Reuse geometry already specified in the Register; document only missing per-tool detail. | One reviewed specification record per canonical tool/family; deterministic anchor/geometry/property tests; explicit unsupported/not-applicable decisions; no duplicated formulas between family modules. | OPEN |
| GAP-DRAW-03 | Tool interaction semantics | `interaction/tool_selector.py`, `toolbar_navigation.py`, `drawing_interactor.py`, `action_sequence.py`, `visual_controller.py`; terminal adapter | Exact UI selection/activation steps, ordered anchor placement, modifier handling, completion/cancel behavior, modal/focus failure states and observable postconditions for each verified capability. Do not duplicate the workflow ownership already defined in the Register. | Per-build interaction traces/fixtures; component tests for ordered actions, cancellation, focus loss and held-input release; independent visual verification of resulting object semantics. | OPEN |
| GAP-DRAW-04 | Market-aware analytical and drawing-tool selection policy | Existing market-state/regime owners, specialist analysis owners, `drawing_tool_catalog.py`, `specifications.py`, `analytical_tool_adapter.py`, `tool_selector.py` | Define a versioned decision matrix mapping each validated market context plus finding type/status/evidence quality/timeframe to eligible analysis methods and eligible drawing-tool IDs. Specify ranking/tie-breaks, exclusions, prerequisites, stale/unsupported capability handling, uncertainty/abstention, no-draw cases and explanation/provenance of each selection. Keep analytical-method selection distinct from GUI drawing-tool selection. | Complete matrix over every approved context/finding/tool family; deterministic positive/negative/ambiguous tests; tests for unavailable build capability and stale/contradictory inputs; traceable decision rationale; evidence that unsupported tools are never selected. | OPEN |
| GAP-LIFE-01 | Object observation, matching and tolerances | `object_detection.py`, `duplicate_detection.py`, `matching.py`, `ownership.py`, `drawing_verification.py`, `reconciliation.py` | Exact normalization fields, semantic identity evidence, duplicate grouping criteria, matching cost/tolerance model, ambiguity boundaries and property-specific verification tolerances. The distinct responsibilities are already defined; only their measurable decision semantics remain open. | Labelled object fixtures; deterministic positive/negative/ambiguous cases; tolerance justification; tests proving unknown/user-owned objects are not mutated and ambiguous matches cannot select a destructive target. | OPEN |
| GAP-ANA-01 | Specialist analysis methods | Existing owners in `domain/analysis/*` listed under Domain analysis ownership in the Register | For each existing specialist: select and version the exact method variant; define formula/predicates, inputs/units, parameters/lookbacks, minimum sample and continuity, warm-up, boundary/equality handling, missing-data behavior, invalidation, output semantics and known limitations. Responsibility descriptions are not algorithm specifications. | A method specification tied to its existing owner; hand-calculated reference vectors; positive/negative/boundary/missing/conflicting cases; deterministic numerical/property tests; independent review of method assumptions. | OPEN |
| GAP-ANA-02 | Indicator/derived-measure scope | Existing specialist analysis owners in `domain/analysis/*`; `contracts/analysis.py` for boundary findings | Bounded approved inventory of indicators/derived measures and exact formula/source reference, input series, parameters, units, warm-up, smoothing, numerical stability, missing-value policy and non-duplication owner. No unbounded indicator catalogue and no duplicate formula in multiple modules. | Approved inventory mapped to one owner per formula; independent reference vectors; deterministic numerical tests; documented exclusions and versioning. | OPEN |
| GAP-ANA-03 | Confidence, evidence and abstention calibration | Specialist analysis owners; `contracts/analysis.py`; `intelligence/analysis_engine.py` | Per-finding-family meaning of confidence/uncertainty, evidence sufficiency and provisional/confirmed/contradictory states; threshold selection; correlated-evidence handling and abstention behavior. Do not compare raw scores across unrelated methods. | Versioned labelled validation sets; calibration and false-positive/negative trade-offs; test vectors for insufficient/contradictory evidence; evidence lineage tests. | OPEN |
| GAP-ANA-04 | Multi-timeframe method parameters | `multi_timeframe.py`, `multi_timeframe_alignment.py`, `timeframe_reconciliation.py`, `intelligence/timeframe_analyzer.py` | Exact alignment window and candle-closure rules, partial/missing interval treatment, freshness acceptance inputs, aggregation completeness and agreement/divergence classification boundaries. Existing ownership split must remain unchanged. | Deterministic fixtures with asynchronous/missing/partial windows, daylight-saving and boundary cases; tests proving no implicit timeframe winner or hidden data acquisition. | OPEN |
| GAP-ANA-05 | Market-condition/regime classification | Existing `domain/market_state/*` and specialist analysis owners; existing analysis coordinator | Specify a multi-dimensional, time-bounded regime model covering trend/range, volatility level and compression/expansion, structural phase/transition, data quality/freshness and uncertainty. Select and version exact rule/statistical method variants; define features, windows, thresholds, confirmation delay, hysteresis, transition/unknown states, invalidation and abstention. Compare candidate methods against a transparent baseline; do not assume HMM, change-point or any other model is inherently superior. | Hand-calculated reference cases; labelled and time-separated validation/test sets; transition, noisy-boundary, stale/missing and ambiguous fixtures; per-state confusion/error metrics and calibration; leakage controls; reproducible tests and documented method decision. | OPEN |
| GAP-ANA-06 | End-to-end analytical coverage and orchestration | Existing specialist owners in `domain/analysis/*`, analysis contracts and `intelligence/analysis_engine.py` | Define the required analysis coverage and eligibility per evidence/timeframe: market structure, trend, bias, momentum, volatility, price action, patterns, support/resistance, supply/demand, visible liquidity hypotheses, confluence, conflicts, multi-timeframe reconciliation and scenarios/invalidation. Define dependency/order of analysis, partial-result behavior, duplicate/correlated evidence controls, finding lineage and conditions under which a specialist is not applicable or must abstain. Do not duplicate specialist formulas in the coordinator. | Coverage matrix mapped to existing owner and test for every method; reference vectors and negative/boundary cases; correlation/conflict tests; partial/insufficient evidence tests; end-to-end traceability from frame to findings; independent review of omissions and overlap. | OPEN |
| GAP-INT-01 | Analysis-to-annotation mapping | Existing `application/analysis_workflow.py`, `application/drawing_workflow.py`, drawing planner and annotation policy owner if already present | Exact eligibility rules mapping each finding type/status to an optional drawing intent; anchor derivation; label/disclaimer; stale/invalidated finding handling; human-confirmation requirements. No finding may automatically imply a drawing by existence alone. | Mapping table and policy tests for confirmed/provisional/conflicting/stale/insufficient findings; traceability from finding to drawing and source evidence; tests that updates do not silently mutate existing drawings. | OPEN |
| GAP-ACC-01 | Capability-level acceptance evidence | Existing test owners in the Register; no new test paths implied | For every gap above, define the exact fixture/test-vector version, commands, environment, target build, expected result and evidence artifact. Distinguish specified, implemented, unit-tested, contract-tested, integration-verified and accepted. | Reproducible evidence indexed by requirement ID and commit; real-platform evidence for every claimed client/build; explicit unsupported status where evidence is absent. | OPEN |

### GAP-VIS-01 — Proposed payload contract (IN REVIEW)

This is a candidate design for review, not an approved implementation contract. It resolves the main ambiguity without creating another Contract, Port or capture path.

**Boundary and representation**

- Keep frame identity, capture timestamps/timebase, target association, dimensions, pixel format, color space, orientation, row stride, crop and image-local-to-screen mapping in the existing future `contracts/visual_frame.py` boundary. The shared `ports/visual_observation_port.py` remains the only frame-acquisition Protocol.
- Prefer one self-contained immutable `bytes` snapshot as the initial payload representation. The capture adapter owns creation of the snapshot; after publication, no producer may mutate or reuse its storage. Consumers retain an ordinary reference for the duration of their work; normal object lifetime releases it. This avoids a borrowed-buffer lease/release protocol in the first implementation.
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

Before changing this gap to SPECIFIED, independently approve the representation, pixel-layout vocabulary, copy policy, failure mapping and named-platform resource profile. Then require contract tests for immutable ownership, exact buffer-length/layout validation, overflow/degenerate dimensions, cancellation before/during/after capture, malformed/truncated data, concurrent requests, repeated captures, producer-buffer reuse and bounded peak memory. Adapter tests must prove the real capture implementation conforms; mocks alone are insufficient. Preserve the target Windows/MetaTrader build, display/DPI envelope, fixture version, command, measurements and commit SHA. No Android support claim follows from Windows evidence.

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

Keep these spaces explicit and typed: captured-image pixels; captured-screen pixels; chart-viewport-local pixels; horizontal chart-slot/bar-index coordinates; time; and price. Image-local-to-screen mapping remains the Vision coordinate mapper's responsibility. The Domain geometry pipeline validates the viewport and scale, solves calibration, evaluates calibration quality, and only then applies forward/inverse transforms. No module may collapse these stages.

A calibration record must be bound to the exact target/chart identity, source frame ID, viewport identity/version, axis observations, scale mode, coordinate origin/orientation and the transformation inputs used to solve it. Pixels from different frames, panes, crops, display origins or target windows must never be combined as if they shared one coordinate system.

**Price-axis model**

- For a verified linear price axis, the candidate mapping is affine in the vertical pixel coordinate: (p(y)=a y+b). The sign of (a) is determined from observed tick ordering and pixel orientation; do not assume that higher prices always correspond to a particular numeric pixel direction.
- For a verified logarithmic axis, fit the affine mapping in log-price space: (ln(p(y))=a y+b), then invert it for price. All anchor prices must be positive and the supported logarithm/base convention must be explicit. Non-positive values, mixed modes or unrecognized scales invalidate this model.
- Reversed axes are handled by the observed mapping direction, not by a separate guessed formula. Percentage, indexed, custom or otherwise unrecognized scale modes remain unsupported until separately specified and validated.
- Only price labels with accepted direct-text evidence and corresponding axis pixel positions from the same frame/region may be calibration anchors. Candle pixels or a visually estimated level cannot be used as an authoritative price anchor.
- Preserve the unrounded estimate and its error bound. Tick quantization is permitted only when a valid tick-size source and units are explicitly available and provenance-bound. If tick size/precision is unknown, do not invent decimals or snap a drawing anchor to a guessed tick.

**Horizontal time model**

- Do not use a single affine mapping from horizontal pixels to Unix time across the entire chart by default. MT5 chart bars may be evenly spaced by bar slot while their elapsed timestamps are irregular because of weekends, sessions, holidays, missing bars or timeframe boundaries.
- Model the geometric mapping from viewport x-coordinate to an ordered chart-slot/bar-index coordinate separately from the mapping from that slot to a timestamp. Timestamp mapping must be based only on accepted visible time-axis labels and other approved visual anchors, with explicit piecewise segments where required.
- A segment must be monotone and must identify its observed anchor interval and uncertainty. Do not interpolate or extrapolate through a detected session gap, missing interval, ambiguous label or unsupported chart mode unless a separately validated rule defines that case.
- A horizontal pixel may be mapped to an exact timestamp only when the visual evidence and validated mapping justify that precision. Otherwise return an interval/estimate with an error bound or an unresolved result; do not manufacture candle timestamps from a nominal timeframe alone.

**Anchor admissibility and fitting**

- Price and time anchors must each carry frame, viewport, axis-region, raw-label, normalized-value, pixel-position and detector-version provenance. Reject anchors with ambiguous text, clipped labels, conflicting candidates, invalid units, duplicate positions, non-finite values or mismatched frames.
- Candidate minimum for a fitted axis model is three distinct, ordered anchors spanning a measurable portion of the relevant viewport. Two anchors may define a simple line mathematically but cannot independently establish residual quality; a two-anchor result is provisional and must not authorize precision drawing.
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

For every canonical ID emitted by the existing drawing catalog, the matrix must contain exactly one current disposition for each explicitly claimed target profile. Reconcile the matrix against the full catalog enumeration; missing rows are unverified, not implicitly supported. Do not add a second tool registry or copy family geometry into the matrix.

**Capability dimensions**

Record these as separate evidence fields; do not collapse them into one optimistic Boolean:

- **Visible availability:** the corresponding menu/toolbar control is visibly present or discoverable through an observed UI path in the named build/profile.
- **Canonical mapping:** the observed UI control is independently mapped to exactly one canonical domain tool ID. Preserve the observed localized label and UI path; localization must not change the canonical ID.
- **Activation:** the visible control can be activated through the approved, allowlisted visual interaction path without invoking hidden APIs or undocumented terminal channels.
- **Object creation/read-back:** a controlled visual interaction can create the expected object class, and an independent visual observation can distinguish that class from plausible alternatives. This proves only capability presence, not correct anchor geometry or property semantics.
- **Additional lifecycle capabilities:** selection, editing and deletion are recorded separately and remain governed by the existing interaction and object-lifecycle owners. A tool is not deemed fully lifecycle-capable merely because it can be created.

**Disposition vocabulary**

- **SUPPORTED** — every required availability, canonical-mapping, activation and object-class read-back field for the claimed capability has direct evidence on the exact named profile.
- **UNSUPPORTED** — direct evidence shows the capability is absent, disabled or unusable under the stated profile/preconditions. Record the observed reason and scope; do not generalize beyond that profile.
- **NOT APPLICABLE** — the capability has no meaningful interpretation for the explicitly named platform/chart mode, with a reason approved for that scope. This is not a substitute for missing evidence.
- **UNVERIFIED** — evidence is missing, incomplete, ambiguous, stale or not independently reproducible. This is the default disposition until the required evidence exists.

Only SUPPORTED capabilities may be offered to the selector. UNSUPPORTED, NOT APPLICABLE and UNVERIFIED entries must fail closed. No fallback to a visually similar but unverified tool is allowed. A catalog entry or vendor help page alone cannot produce SUPPORTED.

**Required matrix record**

Each row must preserve: canonical tool ID and catalog/specification version; platform and exact client edition/build; OS version; display resolution and DPI/scaling; UI locale; chart mode/type and relevant pane/layout; observed menu/toolbar label and exact navigation path; availability/activation result; canonical mapping evidence; expected and observed object class; independent read-back evidence; preconditions and known exclusions; disposition and rationale; capture/fixture ID; test procedure/version; observation date; reviewer; and evidence artifact location. Use explicit unknown values rather than omitting a field whose absence affects the conclusion.

The platform adapter's mapping from a canonical ID to a vendor UI control must be explicit, versioned and evidence-backed. Do not hardcode a presumed vendor enum or assume that a UI label is stable across builds/locales. The mapping remains an adapter concern; Domain catalog and specifications stay platform-neutral.

**Scope and separation of concerns**

- This gap proves only whether a specific tool capability is present and visibly invocable on a named build/profile. Exact anchor count/order, geometry, precision, snapping and properties belong to GAP-DRAW-02.
- Exact click/key ordering, modifiers, focus loss, cancellation and held-input release belong to GAP-DRAW-03.
- Object identity, matching, ownership and safe lifecycle behavior remain under GAP-LIFE-01 and the existing lifecycle owners.
- Market-condition suitability and whether a tool should be selected belong to GAP-DRAW-04. Availability is necessary but never sufficient for selection.
- Windows evidence does not establish Android support. Android remains unverified/unsupported until a separate real-device capability profile and evidence exist.

**Acceptance and closure**

First enumerate every canonical tool ID from the existing catalog and reconcile it against the matrix with no unexplained omissions or duplicate mappings. For each claimed build, capture reproducible evidence of the UI path, activation and independent object-class read-back for every SUPPORTED row. Negative evidence must record the tested preconditions and distinguish genuinely unsupported from simply not found. Re-run the matrix after a client/build, locale, UI-layout or adapter-mapping change that could affect the result.

Before changing this gap to SPECIFIED, approve the matrix schema, profile key, disposition rules, required capability dimensions and the complete canonical-ID coverage. Before VERIFIED, independently reproduce every claimed SUPPORTED/UNSUPPORTED/NOT APPLICABLE disposition on its named target profile and retain the evidence artifacts. Until then, no drawing-tool support or platform parity claim is established.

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
- exact per-platform/client/build support status and evidence;
- anchor count, names, order and coordinate semantics;
- geometry equation/construction, extension and degeneracy behavior;
- tick/precision/tolerance policy;
- supported properties, defaults, modifiers and snapping;
- selection/edit/delete behavior and ownership restrictions;
- visible UI interaction sequence and expected postconditions;
- independent verification fields and tolerances;
- unsupported cases, failure outcomes and reference fixtures/tests.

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

At version 1.2.0, the three critical product requirements are explicitly binding and their missing specification work is decomposed into the central gap register and proof matrix. All newly introduced gaps remain OPEN. This is a documentation-structure improvement only: it does not claim that the methods, regime classifier, selection policy or drawing path are fully specified, implemented, tested or verified. The project is not 100% complete or accepted. The next work must close each gap with independently reviewed specification and reproducible evidence, without duplicating existing ownership.

No source code, tests, package configuration, CI workflow, main branch or platform-support claim is changed by this register.
