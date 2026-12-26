# ADR-0002: Remove unconsumed duplicate chart/interaction placeholders

> Historical decision record. The later status of the remaining candidate modules is resolved by [ADR-0003](ADR-0003-resolve-broker-and-observation-responsibilities.md); this ADR remains authoritative only for its original five removals and the evidence recorded at that time.


- **Status:** Accepted for repository consolidation
- **Date:** 2026-12-26
- **Decision owner:** Repository/Project Owner
- **Scope:** Chart-object adapters, drawing-tool catalog, visual interaction recovery, desktop window focus
- **Related work:** MetaTrader chart-architecture and file-responsibility review. The imported Foundation WB-001 report is not a MetaTrader work item or evidence source.

## Context

The branch contained five modules that either had only a responsibility docstring or were empty, and their stated responsibilities were already owned by canonical modules. The file responsibility register itself described these paths as consolidation candidates and required import, test, documentation, packaging, and external-reference review before removal.

A branch-specific reference scan covered all 285 Git tree blobs: all 145 non-empty Python source files under `src/`, all 10 non-empty Python test files, and all 17 non-empty Markdown files were fetched and searched (172 non-empty files total; 113 blobs are empty). No source or test import/dynamic-load reference to the five candidate modules was found. Documentation references were limited to architecture registers and decision/backlog records; the obsolete register row for `window_focus.py` was removed, while ADR/backlog records intentionally preserve the deletion history. No other non-empty configuration or packaging files exist; `pyproject.toml` and `uv.lock` are empty. This is repository-local evidence and cannot establish whether an unknown external consumer imports an unpublished path.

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
- `adapters/metatrader/terminal_health.py`: retained as an unresolved source path, not an assigned capability, until a distinct approved health-signal source, typed evidence contract, and independent consumer are demonstrated; it must not create a second session/readiness state machine.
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

After deletion, verify the branch tree, candidate absence, canonical-owner presence, documentation consistency, and exact commit history. The responsibility-register reconciliation removed eight duplicate table declarations for maintained source paths, preserving the detailed canonical row for each path. A later full register-to-tree audit corrected an earlier counting defect: the earlier parser filtered non-source entries before checking stale rows, so its zero-stale claim was not valid. The full audit found and removed the obsolete deleted-path row for `adapters/metatrader/window_focus.py`; three other non-source rows are intentionally approved future paths (`adapters/desktop/process_controller.py`, `ports/process_port.py`, and `ports/visual_observation_port.py`) and are explicitly excluded from the source inventory. The corrected inventory is 203 source files, 189 assigned paths, 14 unresolved paths (93.1% assigned), all 203 source paths registered exactly once, zero unregistered source paths, zero duplicate responsibility declarations, and zero stale deleted-path entries. Tests are not run by this ADR and no test result is implied.
