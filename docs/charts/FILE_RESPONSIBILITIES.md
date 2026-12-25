# Chart File Responsibility Register

- Project: MetaTrader
- Document version: 0.1.0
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

## Existing files
Existing files are not silently reassigned or deleted. Before implementation, every existing file must receive one exclusive responsibility, allowed/forbidden duties, dependencies, inputs, outputs and acceptance tests. Similar names do not imply shared ownership. Add files only for uncovered responsibilities that cannot be assigned cleanly to existing modules.

## Header policy
Python modules carry concise metadata, responsibility, forbidden duties, dependency boundary and acceptance intent. Project version is centrally managed; do not duplicate mutable version numbers across unrelated configuration files.
