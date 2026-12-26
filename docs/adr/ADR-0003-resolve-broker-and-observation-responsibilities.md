# ADR-0003 — Resolve broker and observation responsibilities

- Status: Accepted for the architecture/documentation phase
- Date: 2026-12-26
- Scope: The 14-file unresolved responsibility queue in `docs/charts/FILE_RESPONSIBILITIES.md`
- Supersedes: The unresolved status of these 14 paths in the earlier responsibility register; it does not supersede ADR-0001 or ADR-0002.

## Context and evidence

The unresolved queue contained 14 existing source paths. A branch-specific audit was performed against the current feature branch:

- All 149 non-empty Python source files under `src/mt5_human/` were fetched and searched (203 source paths existed before the six empty-file removals) for the 14 candidate module names. No executable import, dynamic load, or runtime consumer was found. The only relevant source reference is `domain/charts/lifecycle/matching.py`, which explicitly reserves duplicate-group results as an optional input from `duplicate_detection.py`; this is an architectural consumer boundary, not an implemented import.
- All 48 Python test paths were checked. At scan time, the 10 non-empty test files were docstring-only and contained no candidate-module imports or behavioral tests; the remaining 38 test files were empty. Four additional test-scope docstrings have since been added without executable test code. The current test inventory is 14 non-empty docstring-only files and 34 empty files. Dedicated test boundaries exist for duplicate grouping, instrument constraints, Market Watch observation, broker context, and manual-trading safety, but their existence does not prove implementation or test coverage.
- The current broker metadata Port permits only explicitly user-supplied/configured metadata or a separately approved read-only source. It expressly excludes broker login, account data, order operations, MetaTrader Python APIs, MQL5 bridges, terminal memory and undocumented IPC.
- The current terminal-session Port and Application terminal-lifecycle workflow already divide terminal status observation from lifecycle/readiness coordination.
- The current Domain models already separate intrinsic symbol specification, broker-specific constraints, instrument session schedules and market-calendar membership.
- No tests, build, type-check, lint or CI were run as part of this architecture audit.

## Decisions

### Remove six source modules

1. `adapters/broker/account_context_reader.py` — account-context acquisition is outside the visual-only/manual-only product boundary and has no approved source or consumer.
2. `adapters/broker/broker_connection.py` — broker connectivity/login is not an approved capability; the project must not introduce an order-capable broker SDK or account session.
3. `adapters/broker/connection_monitor.py` — it has no approved broker connection to monitor and would create an unnecessary second connection lifecycle. Terminal session monitoring remains with `terminal_session.py` and `terminal_lifecycle.py`.
4. `adapters/broker/trading_hours_reader.py` — duplicate acquisition ownership beside `market_session_reader.py`; one calendar acquisition adapter is sufficient.
5. `adapters/metatrader/terminal_health.py` — no distinct health evidence source or independent consumer exists. Terminal observations belong to `terminal_session.py`; readiness/lifecycle decisions belong to `application/terminal_lifecycle.py`. Do not introduce a second health/readiness state machine.
6. `safety/manual_execution_boundary.py` — no distinct runtime boundary exists beyond `safety/manual_trading_policy.py`, `interaction/interaction_policy.py`, and `safety/action_guard.py`. The no-automated-order invariant is enforced by those canonical owners and must be proven by architecture/security tests, not a duplicate empty runtime module. The existing security test boundary remains.

These are unimplemented empty placeholders, except the manual-execution file is empty as well. No implemented behavior is removed.

### Retain and assign eight source modules

| File | Assigned responsibility | Source/consumer boundary and restrictions |
|---|---|---|
| `adapters/broker/broker_profile_reader.py` | Normalize non-secret, explicitly user-supplied broker profile configuration: display identity, region, timezone/calendar reference and symbol naming conventions | No broker login, credentials, account identifiers, connectivity, order permissions or hidden terminal data. Profile data must carry configuration provenance/version. |
| `adapters/broker/instrument_specification_reader.py` | Adapt explicitly approved read-only instrument-specification metadata into the neutral `SymbolSpecification` contract | Distinct from the MetaTrader visible-UI reader. No source is approved by this ADR; adapter remains unavailable until source, licensing, provenance, freshness and security review pass. |
| `adapters/broker/market_session_reader.py` | Acquire/normalize explicitly supplied or approved market/broker calendar intervals for Domain session models | It owns acquisition/translation only. `domain/market_data/market_session.py` owns interval membership semantics; `domain/instruments/trading_session.py` owns instrument-specific schedule/exception definitions. No clock, scheduling or calendar policy duplication. |
| `adapters/broker/symbol_rules_reader.py` | Translate explicitly supplied or approved broker-specific symbol restrictions into `BrokerConstraints` | No broker SDK, login, order API, hidden MT5 API, MQL5 bridge, terminal memory or IPC. Missing/unknown rules remain unknown. |
| `adapters/metatrader/market_watch_reader.py` | Extract only the visible Market Watch panel/table from a provenance-bearing visual frame, preserving row/cell confidence and partial/unreadable states | No hidden terminal data channel or claim that OCR values are authoritative live market data. A dedicated Application consumer and typed Market Watch row contract must be approved before implementation; reuse shared frame/Vision contracts rather than inventing a parallel capture port. |
| `adapters/metatrader/symbol_metadata_reader.py` | Extract symbol specification fields only from an explicitly visible MetaTrader UI panel/dialog and translate them into neutral instrument metadata | No hidden terminal APIs, MQL5, memory/IPC or automatic inference. The adapter observes an already-visible panel; navigation and interaction remain with the approved visual interaction workflow. |
| `domain/charts/lifecycle/duplicate_detection.py` | Pure deterministic grouping of duplicate/near-duplicate normalized chart-object observations, preserving ambiguity and never selecting a destructive winner | `matching.py` is the intended consumer of duplicate-group results. No I/O, pixel detection, ownership decision, mutation or persistence. Keep its algorithm separate from intended-to-observed matching. |
| `domain/instruments/instrument_constraints.py` | Pure cross-model compatibility policy for a `SymbolSpecification` and `BrokerConstraints`, including identity, units and precision/tick compatibility that cannot be validated by either model alone | No acquisition, broker connectivity, order validation/dispatch or duplication of each model's own field invariants. Unknown source facts remain unknown. |

## Consequences and implementation gates

- The six removals reduce source inventory; no replacement modules are created.
- The eight retained files receive explicit ownership in the responsibility register. Their ownership assignment does not mean they are implemented: empty/docstring-only files remain non-functional until code, contracts, consumers and tests exist.
- Broker metadata adapters remain unavailable until each source is explicitly approved. User-supplied configuration is not permission to collect account credentials or connect to a broker.
- Market Watch and symbol-specification observations must use visible UI evidence and shared visual-frame provenance. No new capture Port is approved by this ADR.
- `duplicate_detection.py` and `instrument_constraints.py` require deterministic unit/component tests before they can be considered implemented. The named test files currently contain only empty/docstring-only boundaries.
- The manual-only invariant remains mandatory. No file removal in this ADR weakens the prohibition on automated order submission, modification or closure.
- This ADR resolves ownership and inventory status only. It does not claim implementation, platform support, source approval, test success, build success or runtime readiness.
