# Chart, Drawing and Analysis — Detailed Specification Gap Register

- Project: MetaTrader
- Document version: 1.1.0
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

## 2. Gap status vocabulary

- **OPEN** — required detail has not been specified or evidence is absent.
- **IN REVIEW** — candidate detail/evidence exists but has not passed independent review.
- **SPECIFIED** — exact semantics and acceptance criteria are documented; implementation is not implied.
- **VERIFIED** — executable and, where applicable, real-platform evidence passes for a named scope.
- **NOT APPLICABLE** — explicitly justified for a named tool/platform/build; omission is not allowed.

A gap may not be marked SPECIFIED from a file name, short Docstring, catalogue entry or general prose statement. VERIFIED requires reproducible evidence tied to a commit, environment, tool/client build and test or fixture version.

## 3. Consolidated unresolved specification register

| ID | Area | Existing canonical owner(s) | Missing detail to resolve | Required closure evidence | Status |
|---|---|---|---|---|---|
| GAP-VIS-01 | Frame payload and observation boundary | `contracts/visual_frame.py` (approved future), `ports/visual_observation_port.py` (approved future), capture adapters, `application/market_observation.py` | Exact payload transport/lease model: ownership, mutability, copy policy, lifetime/release, cancellation, maximum dimensions/bytes, partial failure and memory bounds. Metadata alone does not settle payload semantics. | Reviewed lifecycle design; bounded-memory tests; cancellation/release tests; Windows adapter contract evidence; separate Android decision/evidence before any Android claim. | OPEN |
| GAP-VIS-02 | Visual detector quality and confidence | Existing `adapters/vision/*` owners; `contracts/vision_observations.py` (approved future); `application/market_observation.py` | Per-observation-family confidence meaning, detector evaluation method, ambiguity/abstention rules and accepted operating envelope across actual supported client builds, themes, chart types, zoom, DPI, overlays and clipping. Do not invent a universal threshold. | Versioned labelled fixtures; per-detector precision/recall or suitable metrics; false-positive/negative analysis; calibration evidence; drift and known-limitations record; thresholds selected from validation data. | OPEN |
| GAP-GEO-01 | Price/time calibration model | `domain/charts/geometry/scale.py`, `calibration.py`, `calibration_quality.py`, `transform.py`; Vision axis readers | Exact supported scale modes and fitting assumptions; anchor sufficiency/selection inputs; linear/log and reversed-axis handling; residual/coverage/error model; tolerances; out-of-domain and degenerate behavior; invalidation after zoom, scroll, resize, DPI/layout or timeframe changes. Ownership is already defined in the Register; these numerical semantics are not yet complete. | Mathematical specification; deterministic fixtures including boundary/degenerate cases; round-trip/property tests; empirically measured pixel-to-price/time error bounds on named terminal configurations; stale-calibration rejection tests. | OPEN |
| GAP-DRAW-01 | Per-build drawing-tool capability | `domain/charts/drawing/drawing_tool_catalog.py`, `domain/charts/drawing/specifications.py`, `adapters/metatrader/analytical_tool_adapter.py`, `interaction/tool_selector.py` | Exact visible UI availability and behavior for each existing canonical tool ID and each claimed MetaTrader client/build/platform. Every capability must be explicitly supported, unsupported, not applicable or unverified. Do not assume parity across desktop/mobile or builds. | Evidence-backed capability matrix with client/build/platform, observed UI path, preconditions, unsupported states, source evidence and independent post-action verification. | OPEN |
| GAP-DRAW-02 | Tool-specific geometry and properties | Existing family owners under `domain/charts/drawing/*`, canonical `specifications.py` and catalogue | For every existing family owner: exact anchor count/role/order; coordinate semantics; construction and extension rules; degeneracy/ordering constraints; tick quantization; style/property options and defaults; snapping/modifiers; editable/selectable/deletable behavior. Reuse geometry already specified in the Register; document only missing per-tool detail. | One reviewed specification record per canonical tool/family; deterministic anchor/geometry/property tests; explicit unsupported/not-applicable decisions; no duplicated formulas between family modules. | OPEN |
| GAP-DRAW-03 | Tool interaction semantics | `interaction/tool_selector.py`, `toolbar_navigation.py`, `drawing_interactor.py`, `action_sequence.py`, `visual_controller.py`; terminal adapter | Exact UI selection/activation steps, ordered anchor placement, modifier handling, completion/cancel behavior, modal/focus failure states and observable postconditions for each verified capability. Do not duplicate the workflow ownership already defined in the Register. | Per-build interaction traces/fixtures; component tests for ordered actions, cancellation, focus loss and held-input release; independent visual verification of resulting object semantics. | OPEN |
| GAP-LIFE-01 | Object observation, matching and tolerances | `object_detection.py`, `duplicate_detection.py`, `matching.py`, `ownership.py`, `drawing_verification.py`, `reconciliation.py` | Exact normalization fields, semantic identity evidence, duplicate grouping criteria, matching cost/tolerance model, ambiguity boundaries and property-specific verification tolerances. The distinct responsibilities are already defined; only their measurable decision semantics remain open. | Labelled object fixtures; deterministic positive/negative/ambiguous cases; tolerance justification; tests proving unknown/user-owned objects are not mutated and ambiguous matches cannot select a destructive target. | OPEN |
| GAP-ANA-01 | Specialist analysis methods | Existing owners in `domain/analysis/*` listed under Domain analysis ownership in the Register | For each existing specialist: select and version the exact method variant; define formula/predicates, inputs/units, parameters/lookbacks, minimum sample and continuity, warm-up, boundary/equality handling, missing-data behavior, invalidation, output semantics and known limitations. Responsibility descriptions are not algorithm specifications. | A method specification tied to its existing owner; hand-calculated reference vectors; positive/negative/boundary/missing/conflicting cases; deterministic numerical/property tests; independent review of method assumptions. | OPEN |
| GAP-ANA-02 | Indicator/derived-measure scope | Existing specialist analysis owners in `domain/analysis/*`; `contracts/analysis.py` for boundary findings | Bounded approved inventory of indicators/derived measures and exact formula/source reference, input series, parameters, units, warm-up, smoothing, numerical stability, missing-value policy and non-duplication owner. No unbounded indicator catalogue and no duplicate formula in multiple modules. | Approved inventory mapped to one owner per formula; independent reference vectors; deterministic numerical tests; documented exclusions and versioning. | OPEN |
| GAP-ANA-03 | Confidence, evidence and abstention calibration | Specialist analysis owners; `contracts/analysis.py`; `intelligence/analysis_engine.py` | Per-finding-family meaning of confidence/uncertainty, evidence sufficiency and provisional/confirmed/contradictory states; threshold selection; correlated-evidence handling and abstention behavior. Do not compare raw scores across unrelated methods. | Versioned labelled validation sets; calibration and false-positive/negative trade-offs; test vectors for insufficient/contradictory evidence; evidence lineage tests. | OPEN |
| GAP-ANA-04 | Multi-timeframe method parameters | `multi_timeframe.py`, `multi_timeframe_alignment.py`, `timeframe_reconciliation.py`, `intelligence/timeframe_analyzer.py` | Exact alignment window and candle-closure rules, partial/missing interval treatment, freshness acceptance inputs, aggregation completeness and agreement/divergence classification boundaries. Existing ownership split must remain unchanged. | Deterministic fixtures with asynchronous/missing/partial windows, daylight-saving and boundary cases; tests proving no implicit timeframe winner or hidden data acquisition. | OPEN |
| GAP-INT-01 | Analysis-to-annotation mapping | Existing `application/analysis_workflow.py`, `application/drawing_workflow.py`, drawing planner and annotation policy owner if already present | Exact eligibility rules mapping each finding type/status to an optional drawing intent; anchor derivation; label/disclaimer; stale/invalidated finding handling; human-confirmation requirements. No finding may automatically imply a drawing by existence alone. | Mapping table and policy tests for confirmed/provisional/conflicting/stale/insufficient findings; traceability from finding to drawing and source evidence; tests that updates do not silently mutate existing drawings. | OPEN |
| GAP-ACC-01 | Capability-level acceptance evidence | Existing test owners in the Register; no new test paths implied | For every gap above, define the exact fixture/test-vector version, commands, environment, target build, expected result and evidence artifact. Distinguish specified, implemented, unit-tested, contract-tested, integration-verified and accepted. | Reproducible evidence indexed by requirement ID and commit; real-platform evidence for every claimed client/build; explicit unsupported status where evidence is absent. | OPEN |

## 4. Method-specific completion records

The register above identifies the missing work; it does not prescribe one trading methodology or invent parameter values. The following rules govern completion:

1. Do not choose swing/pivot confirmation, trend classification, pattern geometry, support/resistance clustering, supply/demand predicates, liquidity-sweep confirmation, momentum/volatility measures or session interpretation by intuition. Record the chosen method variant and rationale before implementation.
2. Every numeric threshold must have units, scope, derivation/rationale, boundary behavior and a validation basis. A threshold without evidence is a proposal, not an accepted rule.
3. Every method must state what it cannot infer. Visual resemblance is not proof of OHLC, ownership, a chart pattern, liquidity or future price direction.
4. Correlated measures must not be counted as independent confluence. Contradictions and missing evidence must remain visible.
5. Where multiple legitimate method variants exist, record the alternatives and obtain an explicit project decision rather than silently selecting one.
6. No method may produce a guaranteed forecast, order instruction or authority to trade.

## 5. Drawing-tool completion record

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

## 6. Closure and change control

- Resolve the highest-risk open gap first: visual payload/provenance, geometry calibration, build-specific tool capability, then drawing semantics and analysis methods.
- Work only within existing owners and test paths. If ownership is genuinely missing, first update the File Responsibility Register with evidence and a non-duplicative decision; do not create a placeholder.
- Update this register and the affected owner/test references atomically when a gap is specified. Re-read all affected documents after each change.
- A gap becomes VERIFIED only after the executable and relevant real-platform evidence is independently reproduced on the recorded commit.
- If the branch HEAD changes during a review, stop and re-baseline before further edits.
- No gap closure authorizes trading functionality, hidden MetaTrader APIs, MQL5 bridges, terminal memory/IPC or undocumented data channels.

## 7. Current determination

At version 1.1.0, the architecture and file-ownership boundaries are substantially allocated in the two linked canonical documents. The capability-level gaps above remain OPEN unless separately supported by explicit evidence. In particular, this document does not claim that every drawing tool, analysis formula, calibration threshold, visual detector or platform capability is fully specified, implemented or verified.

No source code, tests, package configuration, CI workflow, main branch or platform-support claim is changed by this register.
