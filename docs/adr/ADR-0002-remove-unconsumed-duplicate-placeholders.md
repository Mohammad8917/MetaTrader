# ADR-0002: Remove unconsumed duplicate chart/interaction placeholders

- **Status:** Accepted for repository consolidation
- **Date:** 2026-12-26
- **Decision owner:** Repository/Project Owner
- **Scope:** Chart-object adapters, drawing-tool catalog, visual interaction recovery, desktop window focus
- **Related work:** WB-001 (existing in-progress architecture and ownership audit)

## Context

The branch contained five modules that either had only a responsibility docstring or were empty, and their stated responsibilities were already owned by canonical modules. The file responsibility register itself described these paths as consolidation candidates and required import, test, documentation, packaging, and external-reference review before removal.

A branch-wide text-content scan covered all 285 non-empty/empty text files in the tree inventory (175 non-empty files were fetched and searched; 110 empty files cannot contain textual references). No source, test, package initializer, configuration, or packaging file contained an import or runtime reference to the five candidate paths. Their only in-repository textual references were architectural documentation entries, which are updated as part of this decision. The current `pyproject.toml` and `uv.lock` are empty; no entry-point or package export declaration was found. This is repository-local evidence and cannot establish whether an unknown external consumer imports an unpublished path.

## Decision

Remove only the following non-implementing modules:

| Removed path | Evidence and canonical owner |
|---|---|
| `src/mt5_human/adapters/metatrader/chart_object_reader.py` | Docstring-only consolidation candidate. Visual candidate detection belongs to `adapters/vision/object_detector.py` / `candle_detector.py`; neutral boundary translation belongs to `chart_object_adapter.py`; observation coordination belongs to `application/market_observation.py`. No separate reader behavior or in-repository consumer exists. |
| `src/mt5_human/adapters/metatrader/chart_object_verifier.py` | Docstring-only consolidation candidate. Per-object semantic/geometric verification belongs to `domain/charts/lifecycle/drawing_verification.py`; verification lifecycle/outcome belongs to `application/drawing_workflow.py`. No separate adapter translation or in-repository consumer exists. |
| `src/mt5_human/domain/charts/registry/tool_registry.py` | Docstring-only consolidation candidate. Canonical domain tool registration and lookup belong to `domain/charts/drawing/drawing_tool_catalog.py`; tool schema/anchor semantics belong to `specifications.py`. No independent runtime registry behavior or in-repository consumer exists. |
| `src/mt5_human/interaction/visual_recovery.py` | Docstring-only consolidation candidate. Serialized input transaction cleanup belongs to `interaction/visual_controller.py`; application recovery sequencing and decisions belong to `application/recovery_workflow.py`. No separate recovery primitive or in-repository consumer exists. |
| `src/mt5_human/adapters/metatrader/window_focus.py` | Empty module. Desktop target/window discovery, focus and geometry observation belong to `adapters/desktop/window_observer.py` behind `ports/desktop_port.py`. No MetaTrader-specific focus behavior or in-repository consumer exists. |

No capability implementation is removed because these files contained no executable implementation. The canonical owners remain in the repository and their responsibilities are unchanged.

## Explicit non-deletions

The following paths are not removed by this decision:

- `domain/charts/lifecycle/duplicate_detection.py`: it describes a distinct pure duplicate-grouping algorithm, and `matching.py` explicitly identifies it as an optional input. Its implementation and independent-consumer proof remain open.
- `adapters/metatrader/terminal_health.py`: health-signal collection may remain distinct from terminal-session observation if a separate contract and consumer are justified.
- `adapters/metatrader/market_watch_reader.py`: visible Market Watch panel observation may be a distinct visual capability; it requires a dedicated observation contract and must never use hidden MT5 data.
- `safety/manual_execution_boundary.py`: safety ownership is high-risk and remains unresolved until the exact relationship among manual-only policy, technical interaction allowlisting, authorization guard, and architecture tests is proven.
- Broker metadata readers and other unresolved adapters remain subject to their own source/consumer decisions.

## Consequences

- The source tree no longer contains redundant non-implementing modules for responsibilities already owned elsewhere.
- The file responsibility register and backlog must record the exact dispositions and updated inventory counts.
- No implementation, capability, dependency, test, runtime integration, or compliance status is added or claimed.
- Any future requirement for a distinct capability must first establish a unique responsibility, typed contract, independent consumer, platform boundary, and acceptance evidence; it must not recreate one of these duplicate modules under a new name.

## Verification and limitations

Before deletion, all non-empty repository text files were searched for exact candidate path/module tokens, including Python source, tests, package initializers, documentation, configuration and packaging files. No in-repository import, dynamic-load, test, or entry-point reference was found. Documentation references are migrated in the same consolidation change. Unknown external consumers cannot be enumerated from repository contents; the project currently has no non-empty packaging metadata or declared public package API.

After deletion, verify the branch tree, candidate absence, canonical-owner presence, documentation consistency, and exact commit history. The responsibility-register reconciliation also removed eight duplicate table declarations for maintained source paths, preserving the more detailed canonical responsibility row for each path. A post-change inventory check found 203 source files, 190 assigned paths, 13 unresolved paths, zero unregistered paths, zero stale registered paths, and zero duplicate responsibility declarations. Tests are not run by this ADR and no test result is implied.
