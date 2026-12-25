"""Coordinates safe recovery and reconciliation after interrupted visual operations.

Single responsibility:
    Determine the next safe application step after interruption, timeout,
    cancellation, lost acknowledgement, or inconsistent observed state.
    Recovery is orchestration based on fresh evidence, not a second
    implementation of matching or drawing algorithms.

Owns:
    - Classifying the operation outcome and the reason recovery is needed.
    - Requesting a fresh observation of the affected chart/session.
    - Invoking domain matching and reconciliation policies through their
      declared interfaces.
    - Deciding whether to stop, resume from a verified checkpoint, request
      human review, or permit a narrowly defined safe retry.
    - Preserving partial progress and linking recovery evidence to the
      original operation.

Does not own:
    - Object matching, duplicate detection, ownership rules, or change
      detection algorithms.
    - Low-level input release, terminal restart, process launch, or window
      recovery mechanics.
    - Blind retries, speculative completion, or automatic deletion of
      uncertain objects.
    - Trading/order recovery or any account operation.

Inputs:
    Original operation context and plan, last known outcome, interruption
    cause, fresh observation references, and recovery policy interfaces.

Outputs:
    A recovery decision and traceable status: safely resumed, safely
    completed after reconciliation, stopped, rejected, failed, or requiring
    human review. Uncertainty must remain explicit.

Dependencies:
    May coordinate application observation/drawing workflows, domain
    reconciliation policies, and declared recovery/interaction ports.
    Must not import concrete OS, desktop, MetaTrader, broker, or storage
    adapters.

Safety boundary:
    Re-observe before deciding. Retry only when the operation is proven
    safe/idempotent and the current external state has been reconciled.
    Unknown object ownership or ambiguous state requires a stop or human
    review. Cancellation and deadlines remain effective during recovery.

Acceptance criteria:
    Recovery never assumes an unacknowledged action failed; no blind retry
    occurs; partial work is preserved; every decision is evidence-backed;
    no trading operation is possible.
"""
