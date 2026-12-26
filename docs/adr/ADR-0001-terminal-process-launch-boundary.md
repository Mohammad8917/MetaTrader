# ADR-0001: Isolate terminal process launch behind a dedicated platform port and typed contracts

- **Status:** Accepted for architecture; implementation deferred
- **Date:** 2026-12-26
- **Decision owner:** Repository/Project Owner
- **Scope:** Terminal lifecycle, process launch, platform adapters
- **Related work:** MetaTrader chart-architecture and file-responsibility review. The imported Foundation WB-001 report is not a MetaTrader work item or evidence source.

## Context

The terminal lifecycle is required to coordinate optional startup, bounded readiness waits, session observation, and recovery. The current architecture assigns OS process creation to platform adapters and says that the MetaTrader launcher requests launch through a platform capability, but no dedicated process-launch Port exists.

The existing Ports have different responsibilities:

- `ports/terminal_port.py` declares terminal-session observation and explicitly excludes process creation and executable invocation.
- `ports/desktop_port.py` declares desktop target discovery, focus, and geometry observation and explicitly excludes process launching.
- `ports/input_port.py` declares bounded mouse/keyboard dispatch and must not own process management.

Placing process creation in Application would violate dependency inversion. Extending the terminal-observation or desktop-window Port would mix unrelated capabilities. A generic shell/command interface would create an unnecessarily broad and unsafe capability surface.

## Decision

1. Add `contracts/process.py` as the sole owner of platform-neutral process-start request, result, status and failure data.
2. Add `ports/process_port.py` as the callable Protocol only; it consumes and returns the canonical types from `contracts/process.py` and must not redeclare them.
3. Add `adapters/desktop/process_controller.py` as the Windows Desktop implementation of that Protocol.
4. Add `contracts/terminal.py` as the sole owner of platform-neutral terminal identity, session observation, readiness evidence and declared capability data. It contains data schemas only, not callable interfaces.
5. Keep `adapters/metatrader/terminal_launcher.py` responsible only for validating MetaTrader-specific launch configuration and translating it into a typed `ProcessStartRequest`.
6. Keep `application/terminal_lifecycle.py` responsible for coordinating the optional launch request, bounded waits, independent session/window readiness evidence, cancellation, and recovery.
7. Keep `ports/terminal_port.py` as the callable observation/capability Protocol only. Its data types belong to `contracts/terminal.py`; it does not own process-launch behavior.
8. Keep `ports/desktop_port.py` as desktop target/window observation Protocols only, not process creation or shared visual-frame acquisition.
9. Do not claim Android process-launch support. A future Android implementation requires a separately reviewed capability mapping, platform permissions, and real-device evidence.

The process-start contract must be least-privilege and explicit. It accepts an approved executable identity/path and structured argument vector, never a shell command string or arbitrary script. Environment input is allowlisted and must not inherit or expose secrets unnecessarily. Requests are bounded and cancellable. Results distinguish at least started, denied, unsupported, failed, cancelled, and uncertain outcomes; a successful process start is not terminal readiness.

## Alternatives considered

- **Put process creation in Application:** Rejected because it introduces concrete OS dependencies into the orchestration layer.
- **Put process-start data schemas in `ports/process_port.py`:** Rejected because Ports own callable capability interfaces; the canonical request/result/status data belong in `contracts/process.py`.
- **Put terminal-session data schemas in `ports/terminal_port.py`:** Rejected because platform-neutral session data may be consumed independently of the callable observation interface; `contracts/terminal.py` owns those data schemas.
- **Add process launching to `terminal_port.py`:** Rejected because terminal-session observation and OS process creation have different owners, lifecycles, and platform constraints.
- **Add process launching to `desktop_port.py`:** Rejected because desktop target/window observation is not process lifecycle management and Android is not a desktop target.
- **Let `terminal_launcher.py` call OS APIs directly:** Rejected because the MetaTrader-specific adapter would then own platform process mechanics and would be difficult to verify independently across platforms.
- **Expose a generic command/shell port:** Rejected because it expands authority beyond the single required operation and weakens executable/argument controls.

## Consequences

### Positive

- Application remains independent of OS process APIs.
- Terminal configuration, process creation, terminal observation, and desktop window observation have separate owners.
- Unsupported platform capability is explicit rather than silently emulated.
- The process boundary can be tested independently for executable policy, argument handling, deadlines, cancellation, and failure states.
- The design does not introduce an MT5 Python API, MQL5 bridge, hidden IPC, terminal scripting, or trading capability.

### Costs and constraints

- Four architectural files are added to the approved future implementation scope: `contracts/process.py`, `ports/process_port.py`, `adapters/desktop/process_controller.py`, and `contracts/terminal.py`.
- Windows process behavior requires controlled integration evidence in addition to contract tests.
- Android remains unsupported for process launch until a separate implementation and real-device verification exist.
- A started process must still pass independent terminal-session and chart-readiness checks.

## Implementation and verification gate

Implementation is deferred. Do not create empty placeholder files. When the relevant implementation stage is authorized, the four files must be created with typed data contracts, a Protocol-only Port, and adapter behavior, with tests covering:

- executable identity/path validation and allowlisting;
- structured argument vectors and prohibition of shell execution;
- bounded execution, deadlines, cancellation, and resource cleanup;
- explicit denied, unsupported, failed, cancelled, and uncertain outcomes;
- no secret leakage through arguments, environment, logs, or errors;
- Protocol conformance and Windows integration behavior;
- terminal-session contract validation and separation of process-start, process-presence, window-readiness, session-readiness and chart-readiness states;
- proof that process-start success is not treated as terminal or chart readiness.

No runtime capability, platform support, test pass, or compliance status is claimed by this ADR.

## Review triggers

Revisit this decision if Android process launch becomes a verified requirement, the process capability must support a materially different lifecycle, executable policy changes, or a platform-specific security review identifies a weakness in the approved boundary.
