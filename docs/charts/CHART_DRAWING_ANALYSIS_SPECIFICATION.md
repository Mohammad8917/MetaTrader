# Chart Understanding, Drawing and Market Analysis — Normative Specification

- Project: MetaTrader
- Document version: 1.0.0
- Status: Normative target specification; implementation and verification are not implied
- Scope: chart perception, chart-state understanding, analytical reasoning, drawing-tool planning, visual interaction and independent verification
- Python target: CPython 3.13–3.15, subject to the repository's separately recorded compatibility evidence
- Repository: https://github.com/Mohammad8917/MetaTrader

## 1. Purpose and governing principles

This document defines the required product behavior and engineering contracts for a system that understands MetaTrader charts, performs evidence-based market analysis and creates or manages chart drawings through visible, bounded UI interaction. The intended experience is comparable to a careful human chart analyst and chart operator: observe the current chart, understand its context, reason from explicit evidence, choose an appropriate visual tool, place it accurately, inspect the result and correct only when the observed state justifies correction.

"Human-like" describes contextual perception, disciplined reasoning, tool selection, interaction sequencing and verification. It does not mean unrestricted computer control, imitation of arbitrary mouse movements, hidden terminal access, or autonomous trading.

The following rules are mandatory:

1. Visual evidence is the authoritative input for chart/UI understanding in this product. Every observation must retain source-frame identity, capture time, coordinate space, confidence, uncertainty and provenance.
2. Analytical conclusions must be traceable to validated inputs, explicit methods, parameters and timeframes. The system must distinguish observed facts, derived findings, hypotheses and unavailable information.
3. Drawing intent, geometry, tool capability, UI interaction and post-action verification are separate responsibilities.
4. The system must fail closed when chart identity, focus, calibration, evidence freshness, tool support, authorization or outcome is uncertain.
5. The system must never submit, modify, cancel or close a trading order; manage a position; change account state; or invoke a trading capability. This prohibition is absolute and cannot be overridden by configuration, user authorization, a tool catalogue or an adapter.
6. No hidden MetaTrader Python API, MQL5 bridge, terminal memory, undocumented IPC, private protocol or other non-visible data channel may be used to fill gaps in visual evidence.
7. A documented responsibility, schema or algorithm is not an implemented capability. Implementation, platform support and verification require independent evidence.

The key words MUST, MUST NOT, REQUIRED, SHOULD and MAY are normative requirements.

## 2. Product scope and capability boundary

### 2.1 In scope

- Identify the intended terminal, chart, symbol, timeframe, visible chart region and relevant UI state from approved visual observations.
- Understand chart layout, viewport, visible price/time axes, scale, zoom, scrolling, subwindows and visible overlays.
- Extract visual candidates for candles, labels, axes, chart objects, toolbar controls and relevant UI states while preserving uncertainty.
- Normalize and validate observations before Domain analysis.
- Analyze validated price/structure evidence, including trend, market structure, momentum, volatility, price action, chart patterns, support/resistance, supply/demand, liquidity evidence and multi-timeframe relationships where the required inputs are available.
- Produce explainable findings, scenarios and candidate chart annotations.
- Plan, select and use verified non-trading drawing tools through visible UI operations.
- Verify drawing semantics and geometry independently after interaction.
- Preserve user-owned and unknown chart objects; reconcile uncertain operations before recovery.
- Persist structured analysis, operation records and evidence according to explicit privacy and retention policy.

### 2.2 Explicitly out of scope

- Automated order submission, modification, cancellation or closure; position management; account actions; or trade execution.
- Claims of authoritative OHLC, tick, volume, order-book or broker data when those facts were not obtained from an explicitly approved and evidenced source.
- Guessing unreadable, clipped, stale or missing values.
- Hidden terminal APIs, MQL5 integration, memory inspection, undocumented IPC or private protocols.
- Unbounded desktop control, arbitrary shell/keyboard commands, blind retries or uncontrolled UI navigation.
- Treating an image classifier's output or a model-generated explanation as verified market truth.
- Claiming Windows/Android parity without independent platform and target-client verification.

Analytical entry/exit levels, stop/target references and scenario triggers, if present, are descriptive candidate values for human review and optional visual annotation only. They are not instructions to place, modify or close orders and must not be connected to an execution path.

## 3. Human-like closed-loop operating model

The complete operating loop is:

1. **Orient:** identify target terminal/window, chart identity, symbol, timeframe, visible region, focus and UI state.
2. **Observe:** acquire a bounded fresh frame through the approved visual-observation Port.
3. **Assess evidence:** evaluate frame quality, clipping, occlusion, scale, axis readability, layout changes and observation completeness.
4. **Perceive:** produce typed visual candidates with frame provenance, pixel coordinates, confidence and uncertainty.
5. **Normalize:** map candidates into canonical chart/market representations only when the required evidence and calibration are valid.
6. **Validate:** enforce chart, instrument, timeframe, temporal, numerical and structural invariants.
7. **Analyze:** run only the analyses whose required inputs are available and valid; preserve missing evidence and conflicting findings.
8. **Decide:** compose a traceable, reviewable conclusion and determine whether a visual annotation is justified.
9. **Plan:** create a side-effect-free drawing plan with exact tool identity, anchors, coordinate semantics, style and expected postconditions.
10. **Authorize:** check policy, requested autonomy mode, target identity, state version, freshness, supported capability and action bounds.
11. **Interact:** execute one serialized, bounded, allowlisted visual interaction transaction.
12. **Re-observe:** obtain a new frame; never treat input acknowledgement as proof of the result.
13. **Verify:** compare the observed chart object and chart state with the intended semantic and geometric specification.
14. **Reconcile:** classify success, failure, partial completion or unknown outcome; preserve evidence and uncertainty.
15. **Recover:** take only a separately authorized, safe recovery action after fresh observation and reconciliation; never blindly repeat a possibly completed action.

Every stage has explicit input, output, failure and cancellation semantics. No stage may silently substitute guessed data for missing evidence. The system must be able to stop safely at any stage and report what it knows, what it does not know and why.

### 3.1 Operating modes

The application must expose explicit, auditable modes:

- **Observe-only:** acquire and report chart/UI evidence; no chart mutation.
- **Analyze-only:** analyze accepted observations; no chart mutation.
- **Recommend:** produce proposed drawings and explain their rationale; do not interact with the chart.
- **Authorized visual drawing:** create or update only explicitly permitted non-trading chart objects under the configured policy and authorization scope.
- **Human-confirmed correction:** propose a correction after verification detects a mismatch; execute only after the required confirmation/policy gate.

Mode transitions must be explicit and recorded. A more permissive mode must never be inferred from silence, a previous session or an analysis result. No mode enables trading.

## 4. Chart identity, state and geometry

### 4.1 Chart identity and context

An accepted chart context must distinguish, where visually available and sufficiently reliable:

- terminal/client identity and target-window identity;
- chart identity and chart instance;
- symbol/instrument label exactly as displayed;
- timeframe exactly as displayed;
- chart region and subwindow identity;
- visible price and time ranges;
- scale mode (linear/logarithmic or other supported mode), price-axis orientation and time-axis direction;
- zoom/scroll/viewport state;
- chart type and visible overlays/indicators when identifiable;
- active selection, modal dialogs, context menus, toolbar state and focus;
- source frame, capture time, freshness reference and calibration version.

Unknown fields remain explicitly unknown. Symbol or timeframe must not be inferred solely from an ambiguous title, stale memory or a previous chart context.

### 4.2 Coordinate spaces

The implementation must define and keep distinct:

- frame/image-local pixel coordinates;
- captured-screen pixel coordinates;
- target-window coordinates;
- chart-plot-local pixel coordinates;
- logical time coordinates;
- price coordinates with instrument precision/tick semantics;
- object-local anchor coordinates where required.

Every transform must state its source and destination spaces, units, calibration/source version, validity region and error bounds. A coordinate from one space must never be silently interpreted as another. Pixel-to-screen mapping belongs to the visual coordinate mapper; pixel-to-time/price mapping belongs to calibrated chart geometry. Neither may be duplicated in interaction dispatch.

### 4.3 Calibration and invalidation

Calibration must be based on current visual evidence for the relevant chart and frame. It must account for chart boundaries, axis labels/ticks, scale mode, viewport, DPI/display scaling, window geometry, chart resize, subwindow changes, zoom, scroll, symbol/timeframe changes and layout changes.

Calibration is invalidated whenever a change can alter the relevant mapping. A stale or weak calibration blocks drawing and coordinate-sensitive actions. Extrapolation beyond the calibrated region is prohibited unless a separately tested transform explicitly supports it. Calibration quality must report residual/error evidence, coverage, confidence and reasons for rejection; a single opaque score is insufficient.

### 4.4 Numerical and temporal correctness

- Prices must retain exact decimal/tick-size semantics; binary floating-point approximations must not silently change a price level.
- Time values must be timezone-aware where they represent instants; candle/timeframe alignment must define interval boundaries and session/calendar assumptions.
- Pixel rounding, price quantization and time snapping must be explicit, deterministic and tool-specific.
- Missing, conflicting or unreadable axis values must remain missing/uncertain; do not fabricate interpolated market facts.
- Every derived value must retain instrument, timeframe, units, calculation parameters and source provenance.

## 5. Visual perception and observation requirements

Vision adapters produce evidence, not final Domain truth. They must support typed observations for:

- chart/window/plot-region and subwindow candidates;
- visible symbol/timeframe/title text candidates;
- price-axis and time-axis label candidates;
- grid/tick candidates and chart-layout geometry;
- candle-shaped pixel candidates and their visible bounds;
- drawing-object candidates, anchor candidates and style/selection evidence;
- toolbar/control candidates and observed selected-tool state;
- image quality, blur, clipping, occlusion, scaling and readability evidence.

Each observation must carry at least: frame ID, source region, pixel-coordinate space, timestamp/freshness reference, detector/method identity and version, confidence semantics, uncertainty/reasons, partial/unreadable status and relevant raw evidence reference.

OCR text must remain raw until a separately defined parser validates its interpretation. Candle candidates do not become OHLC bars without a documented reconstruction method and validation. Drawing-object candidates do not become canonical object identities or ownership claims merely because a detector found a line-like shape. Toolbar candidates do not prove a tool is selected.

Vision must preserve multiple plausible interpretations when ambiguity exists. It must not force a single answer where evidence is insufficient. Model-based detectors must be evaluated against representative labelled datasets for supported terminal builds, themes, zoom levels, display scaling and chart conditions. Dataset coverage, known failure modes, false-positive/false-negative behavior and drift must be recorded.

## 6. Drawing system — required capabilities

### 6.1 Drawing specification model

Every drawing tool must have one canonical Domain specification containing:

- stable tool ID and human-readable name;
- tool family and supported platform/client-build capability references;
- exact anchor count and anchor roles/order;
- anchor coordinate semantics (time/price, chart-local, screen-local or tool-specific);
- geometric construction rules and extension behavior;
- valid/invalid anchor constraints and degeneracy rules;
- style properties and defaults (color, width, line style, fill, opacity, text/font where applicable);
- snapping behavior and supported modifiers;
- semantic meaning, if any, without confusing visual geometry with an analytical conclusion;
- editability, selection, deletion and object-lifecycle capabilities;
- required UI interactions and expected postconditions;
- unsupported states, version constraints and verification method.

The Domain specification is platform-neutral. The MetaTrader adapter maps it to a visible UI capability only after the exact terminal/client build and behavior are verified. A tool ID in the catalogue is not proof that the current terminal supports it.

### 6.2 Minimum tool families to inventory

The canonical catalogue must explicitly adjudicate each family below as **supported**, **unsupported**, **not applicable** or **not yet verified** for each target MetaTrader client/build. Do not silently omit a family or claim universal support.

**Lines and rays**
- horizontal line;
- vertical line;
- trend line / segment;
- ray;
- extended line;
- angle/trend-angle line where supported;
- crosshair or measurement line only as a read/measure capability, not a drawing object unless verified.

**Channels and geometric constructions**
- parallel channel;
- equidistant channel;
- regression channel only if the target client exposes a verified tool and its construction semantics are documented;
- pitchfork/Andrews' pitchfork and other multi-anchor channel tools only when exact anchor semantics and build support are verified.

**Shapes and regions**
- rectangle;
- ellipse/oval;
- triangle/polygon where supported;
- text/label;
- arrow, marker and symbol objects;
- filled regions and bounded zones where supported.

**Fibonacci and proportional tools**
- Fibonacci retracement;
- Fibonacci expansion/extension;
- Fibonacci channel;
- Fibonacci time zones/arcs/fan where supported;
- other ratio-based tools only with documented anchor order, ratio set, direction and extension semantics.

**Specialized analytical tools**
- Gann line/fan/grid and similar specialized constructions only if visible UI support, semantics and verification are proven;
- ruler/measurement tools as read-only measurement capabilities unless the target client creates a persistent chart object.

This list is a required coverage inventory, not a claim that every tool exists in every MT5 build or platform. The catalogue must record evidence and support status per capability. No fallback to a visually similar but semantically different tool is allowed without an explicit, reviewed equivalence rule.

### 6.3 Anchor and geometry semantics

For every tool, define anchor roles, order and cardinality. Examples:

- horizontal line: one price anchor; horizontal extent semantics and visibility behavior must be explicit;
- vertical line: one time anchor;
- trend line/segment: two ordered time-price anchors;
- ray: two ordered anchors plus explicit extension direction;
- extended line: two anchors plus explicit extension on both sides;
- parallel channel: documented base-line anchors plus an offset/parallel anchor; exact UI anchor sequence must match the verified MT5 tool;
- rectangle: two opposite-corner anchors with normalized bounds and explicit treatment of reversed drag direction;
- ellipse: bounding-box or center/radius construction as actually supported; never assume one from the other;
- Fibonacci retracement: ordered swing anchors, direction, ratio set, level visibility and extension behavior;
- text/label: anchor plus text/style payload, with escaping and length limits.

The specification must define degenerate cases (coincident anchors, zero-width/height bounds, invalid time ordering, non-finite prices, out-of-range coordinates), precision, snapping and tolerance. Invalid geometry is rejected before UI interaction.

### 6.4 Drawing intent and planning

A drawing intent must identify the target chart, analytical rationale or user instruction, desired tool, semantic purpose, exact anchors, style, ownership/authorization scope, source findings and expected postconditions.

The planner must:
- validate chart identity and context;
- validate every anchor and transform;
- verify that the requested tool is in the approved capability catalogue for the actual client/build;
- detect whether the intended object already exists or conflicts with an existing/user-owned object;
- produce a deterministic, side-effect-free plan;
- state all preconditions, ordered UI steps, deadlines, cancellation points and expected observations;
- reject unsupported, ambiguous, stale or unauthorized plans with explicit reasons.

The planner must not dispatch mouse/keyboard input, choose market direction, invent anchor values or silently change the requested tool.

### 6.5 Object identity, ownership and lifecycle

The system must distinguish:
- objects created by this application and verifiably tracked as such;
- objects explicitly designated by the user for management;
- objects observed but not attributable;
- objects owned by the user/terminal/other tools;
- ambiguous or duplicate observations.

Ownership requires evidence and must never be inferred from visual similarity alone. Unknown and user-owned objects are read-only by default. Every managed object needs a stable application identity, chart binding, intended specification, creation/last-observed evidence, lifecycle state and provenance.

Lifecycle operations must separately define create, observe, match, update, move, restyle, hide/show, delete and recover. Destructive operations require explicit authorization and stronger identity verification. Duplicate detection must preserve ambiguity; it must not choose a destructive winner. Matching must compare semantic identity and geometry, not only pixel proximity.

### 6.6 Interaction and post-action verification

A drawing transaction must be serialized and bounded. Before dispatch, re-check target identity, focus, chart state version, frame freshness, calibration, tool capability, authorization and absence of blocking modal state. Dispatch only typed allowlisted input commands. Release held inputs on cancellation/failure where supported.

After dispatch, capture a new frame and independently detect/normalize the resulting object. Verify:
- correct chart and subwindow;
- correct object/tool type;
- anchor count, ordering and values within empirically justified tolerances;
- correct extension/direction/parallelism/bounds/ratio levels;
- style/text properties where observable;
- object identity/ownership evidence;
- no unintended chart or UI side effects.

Verification must report per-property results and evidence. A successful click sequence is not success. If the result is partial or unknown, freeze further mutation of that object and require fresh observation/reconciliation before recovery. Never retry a potentially completed drawing blindly.

## 7. Market analysis — required analytical capabilities

### 7.1 General analysis contract

Every analytical module must declare:
- purpose and explicit non-responsibilities;
- required input types, units, instrument and timeframe;
- minimum data/observation sufficiency and continuity requirements;
- algorithm/method and version;
- parameters, lookback windows and threshold definitions;
- output schema, including finding type, value/range, direction where applicable, confidence, uncertainty, invalidation and limitations;
- provenance to source observations and intermediate findings;
- unavailable/partial/contradictory/error outcomes;
- deterministic tests and labelled reference cases.

Analysis consumes normalized, validated, provenance-bearing data. It does not read screenshots, acquire data, call OS/MT5 APIs, persist records, draw objects or execute trades. The top-level engine coordinates; it must not duplicate specialist calculations.

### 7.2 Required analysis domains

**Market structure**
- identify validated swing highs/lows and their ordering;
- classify higher highs/lows, lower highs/lows, ranges and structural breaks;
- distinguish confirmed pivots from provisional pivots that require future bars;
- define pivot confirmation, lookback, equal-high/low tolerance and invalidation;
- preserve timeframe and source evidence.

**Trend**
- classify direction, persistence, strength and transition state using explicit structural/price evidence;
- define trend initiation, continuation, weakening, invalidation and range/unclear states;
- avoid treating a single indicator or one swing as sufficient proof.

**Momentum**
- define the selected momentum measures, units, periods, smoothing and interpretation;
- distinguish acceleration/deceleration, divergence and unavailable evidence;
- avoid double-counting correlated indicators as independent confluence.

**Volatility**
- measure realized/range volatility and expansion/contraction from validated series;
- define lookback, normalization, regime boundaries and instrument/timeframe comparability;
- never infer risk sizing or authorize an order.

**Price action**
- classify local candle behavior and multi-candle sequences only from validated OHLC;
- define exact pattern predicates, required bars, invalidation and context;
- do not convert pixel candidates directly into OHLC truth.

**Chart patterns**
- classify multi-swing geometric formations from validated pivots and price geometry;
- define required pivots, geometry/tolerance, completion status, breakout/invalidity conditions and alternative interpretations;
- do not conflate visual shape resemblance with a confirmed pattern.

**Support and resistance**
- derive levels/zones from documented structural/price evidence;
- define clustering, touch/interaction semantics, tolerance, strength, freshness and invalidation;
- distinguish a level from a zone and preserve the derivation method.

**Supply and demand**
- define base/displacement/imbalance/mitigation evidence, zone boundaries and invalidation;
- keep this methodology distinct from generic support/resistance and liquidity;
- do not label a zone solely from a visually attractive rectangle.

**Liquidity**
- identify equal-high/low clusters, candidate pools, sweep/reclaim and rejection evidence from validated price structure;
- define clustering tolerance and confirmation rules;
- do not claim hidden order-book liquidity or broker depth without a separately approved source.

**Indicators and derived measures**
- every indicator must have an explicit formula/reference definition, input series, parameters, warm-up requirements, units, missing-data behavior, numerical stability rules and test vectors;
- indicators are evidence/features, not standalone market truth;
- indicator families must be inventoried and individually approved; no unbounded indicator collection or duplicated formulas across modules.

**Market context and sessions**
- use only explicit, provenance-bearing instrument/session/calendar inputs;
- distinguish configured schedules from verified broker facts;
- preserve timezone, daylight-saving and session-boundary assumptions;
- never infer unavailable calendar or broker metadata.

**Multi-timeframe analysis**
- identify every participating timeframe and its accepted observation/data window;
- validate temporal alignment, candle closure status, missing intervals and freshness before comparison;
- keep per-timeframe analysis separate from aggregation, alignment and reconciliation;
- classify agreement, divergence and unresolved conflict without silently selecting a winner;
- do not claim a complete multi-timeframe view until all required observations are actually acquired and accepted.

**Confluence and conflicts**
- combine only independent, compatible findings;
- track evidence lineage so correlated inputs are not counted as independent confirmation;
- preserve contradictions and missing evidence;
- expose coverage, dependency, uncertainty and reasons for the aggregate result;
- confluence must never erase a conflict.

**Scenario composition**
- compose a reviewable scenario from existing findings, candidate levels, trigger conditions and invalidation criteria;
- do not recalculate specialist findings or candidate levels;
- scenarios remain analytical descriptions, not trade instructions or executable orders.

### 7.3 Analysis result and confidence policy

Each finding must be one of: confirmed-under-defined-method, provisional, conflicting, insufficient-evidence, unavailable, invalid-input or failed. "Confirmed" means that the stated method's preconditions and validation rules passed; it does not mean future market movement is certain.

Confidence must have a documented meaning and calibration method for each finding family. Do not compare raw scores from unrelated detectors or analyses as if they were equivalent probabilities. Thresholds must be selected from representative validation data, documented with false-positive/false-negative trade-offs, and versioned. No universal confidence threshold may be invented merely to make the workflow proceed.

The engine must expose:
- evidence supporting and opposing the finding;
- missing inputs and known limitations;
- method/version and parameters;
- source instrument/timeframe and observation IDs;
- confidence/uncertainty semantics;
- invalidation conditions and expiry/freshness;
- conflicts with other findings.

If evidence is insufficient, the correct output is uncertainty or abstention, not a forced conclusion.

## 8. Analysis-to-drawing integration

Analysis and drawing are connected only through an explicit, reviewable mapping:

1. Analysis emits a typed finding with provenance and a supported visual-annotation intent, if applicable.
2. A separate annotation policy decides whether the finding is eligible for display, whether a human confirmation is required and which visual representation is permitted.
3. The mapping creates a Drawing Intent with exact anchors derived from validated values and chart geometry.
4. The drawing planner validates tool semantics, capability, ownership and chart context.
5. Interaction executes only after policy/authorization checks.
6. Independent verification checks the visible result against the intended finding/geometry.

A finding must not automatically become a drawing merely because it exists. Conflicting, provisional, stale or low-evidence findings must be labelled or withheld according to explicit policy. A drawing must retain a link to the finding and source evidence that caused it. Updating or invalidating an analysis finding must not silently delete or move an existing drawing; lifecycle policy and authorization decide the appropriate action.

## 9. Safety, autonomy and human control

- Visual chart operation is the maximum automation authority.
- Trading/order capabilities are prohibited at every layer, including Domain, Application, Contracts, Ports, Adapters, UI automation and configuration.
- Human authorization is required according to the active operating mode and configured action scope; authorization must be specific, auditable, time-bounded and revocable.
- A user confirmation for a visual drawing cannot authorize a trading action.
- The system must not disguise analytical uncertainty as certainty or present candidate levels as guaranteed outcomes.
- The system must not alter account, terminal trading settings, symbol selection in a way that causes financial side effects, or any non-chart state outside the approved capability list.
- If the UI state is ambiguous, focus is lost, a modal dialog appears, a tool is unsupported, calibration expires, or an input result is uncertain, stop and report; do not improvise.
- All actions must be attributable to a request, policy decision, plan, interaction receipt and post-action evidence.

## 10. Error taxonomy and recovery

At minimum, distinguish: target-not-found, wrong-target, focus-lost, chart-identity-uncertain, symbol/timeframe-unreadable, frame-unavailable, frame-stale, image-quality-insufficient, region-clipped, OCR-ambiguous, detector-ambiguous, calibration-missing/stale/poor, transform-out-of-domain, data-insufficient, data-invalid, data-conflicting, unsupported-tool, unsupported-platform, authorization-denied, precondition-changed, dispatch-denied, dispatch-timeout, partial-input, input-release-uncertain, post-action-observation-failed, object-not-found, object-match-ambiguous, geometry-mismatch, semantic-mismatch, style-mismatch and outcome-unknown.

Errors must be typed, contextual and recoverable only through an explicit policy. Recovery must begin with fresh observation and reconciliation. A retry is permitted only when the operation is proven not to have taken effect or is demonstrably idempotent and safe. Unknown outcomes are not retryable.

## 11. Performance, resource and privacy requirements

- Bound frame dimensions, bytes, capture rate, detector runtime, analysis lookback, memory, queue depth, UI action count and end-to-end deadlines.
- Define cancellation and resource release for every frame, buffer, model task and interaction.
- Avoid unbounded full-screen polling and repeated expensive analysis when the accepted state has not changed.
- Cache only with explicit chart/frame identity, version and invalidation rules; stale cache must never override new evidence.
- Treat screenshots, symbol/account labels and broker details as sensitive. Minimize collection, redact where appropriate, restrict access and define retention/deletion.
- Logs must not contain credentials, authentication tokens or unnecessary personal/account data.
- Performance targets must be measured on named supported hardware/client configurations; do not publish unsupported latency claims.

## 12. Verification and acceptance gates

A capability is not accepted because its file exists, its Docstring describes it, a mock returns success or a diagram shows the intended flow. Acceptance requires all applicable evidence below.

### 12.1 Chart perception and geometry

- labelled image fixtures cover supported terminal builds, themes, chart types, zoom/DPI, overlays, clipping and layout changes;
- tests assert chart/plot/axis regions, symbol/timeframe extraction, candle/object/toolbar candidates and uncertainty handling;
- calibration tests cover linear/log scales, reversed/degenerate axes, resize, zoom, scroll, subwindows, DPI and out-of-domain coordinates;
- coordinate transforms have round-trip/property tests and empirically measured error bounds;
- stale frame/calibration and ambiguous identity must block interaction.

### 12.2 Drawing tools and lifecycle

- every catalogue entry has a per-build support record and evidence source;
- contract tests validate anchor cardinality/order, geometry, style, extension and invalid/degenerate cases;
- deterministic unit/property tests cover coordinate mapping, precision, snapping, matching, duplicate ambiguity, ownership and lifecycle transitions;
- component tests cover tool selection, toolbar observation, ordered interaction, cancellation, focus loss and held-input release;
- real-platform integration tests create representative drawings on a non-production chart, capture the result and independently verify semantic/geometric correctness;
- tests prove user-owned/unknown objects are not mutated and uncertain outcomes do not trigger blind retries;
- end-to-end tests exercise observe → analyze → plan → authorize → draw → re-observe → verify → reconcile;
- security tests prove no order operation or hidden MT5 data channel exists.

### 12.3 Analysis

- each analysis method has a written algorithm specification and versioned labelled reference dataset/test vectors;
- tests cover positive, negative, boundary, missing, malformed, conflicting, stale and insufficient-data cases;
- numerical tests cover exact tick semantics, finite values, precision, ordering, warm-up and deterministic output;
- temporal tests cover timezone, daylight-saving transitions, interval boundaries, candle closure and multi-timeframe alignment;
- property/metamorphic tests cover invariants and transformations that should preserve or predictably change findings;
- mutation testing or equivalent fault-sensitivity evidence is used for critical decision rules;
- evaluation reports precision/recall or other appropriate metrics, false-positive/false-negative costs, calibration and dataset limitations;
- no model/analysis is promoted to accepted status solely on a single accuracy score.

### 12.4 Operational and platform acceptance

- architecture tests enforce dependency direction and prohibit hidden APIs/order capabilities;
- contract tests prove adapters honor neutral contracts and explicit unsupported/uncertain states;
- Windows Desktop and each claimed MetaTrader build require real integration evidence;
- Android remains unsupported until its own adapter, capability profile, permission/lifecycle tests and real-device evidence pass;
- cancellation, recovery, resource limits, privacy and security tests must pass;
- the exact commit, environment, commands, results, datasets and known limitations are retained as reproducible evidence.

A capability status must be one of: **specified**, **implemented**, **unit-tested**, **contract-tested**, **integration-verified**, **accepted** or **unsupported**. These states are not interchangeable. "Accepted" requires all applicable gates and named platform scope. A feature must not be advertised beyond its proven status.

## 13. Required deliverables before implementation

Before implementing any chart, drawing or analysis capability, its specification package must include:

1. unique requirement identifier owned by this repository (never an imported Foundation ID);
2. user-visible behavior and explicit non-goals;
3. exclusive file/module owner and allowed/forbidden dependencies;
4. canonical input/output Contract or Domain type;
5. algorithm/geometry/tool semantics and version;
6. preconditions, invariants, units, precision and temporal semantics;
7. confidence/uncertainty and insufficient-evidence behavior;
8. failure taxonomy, cancellation and recovery policy;
9. security/authorization and manual-only boundary impact;
10. deterministic acceptance tests and real-platform evidence plan;
11. dependencies and implementation order;
12. status and evidence links.

No new source file should be added if an existing module can own the responsibility without violating separation of concerns. Conversely, do not overload an existing file with multiple unrelated policies merely to reduce file count. Every proposed file must have a distinct consumer and testable responsibility.

## 14. Relationship to the architecture and responsibility register

- [Chart Architecture](ARCHITECTURE.md) defines layer boundaries and the overall platform-neutral architecture.
- [Chart File Responsibility Register](FILE_RESPONSIBILITIES.md) defines exclusive ownership for repository paths and records implementation/inventory evidence.
- This document defines the normative product behavior, chart/drawing/analysis semantics and acceptance requirements for this scope.
- If a file-responsibility entry conflicts with this specification, do not resolve the conflict by silently changing code. Record the discrepancy, identify the affected owner and update the relevant documents atomically before implementation.
- Imported Foundation standards, identifiers, approvals and work records are not authority for this project unless separately reviewed and explicitly adopted under project governance.

## 15. Current status at specification creation

This specification defines a target, not a completion claim. At the inspected feature-branch checkpoint, the source and test tree was previously found to contain empty or Docstring-only files, and no executable chart/drawing/analysis pipeline or runnable test suite was established. The current branch must be re-audited before relying on that inventory statement. No tool family, analysis algorithm, Windows capability or Android capability is considered implemented or accepted merely by inclusion in this document.

**Acceptance statement:** The chart, drawing and analysis scope is not complete until every applicable requirement in this specification has an assigned owner, canonical contract, implementation, executable tests and reproducible evidence for each claimed platform/build. Documentation completeness is necessary, never sufficient.
