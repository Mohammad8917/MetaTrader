"""Coordinates analysis use cases over validated chart observations.

Single responsibility:
    Orchestrate the requested analysis by selecting and sequencing analysis
    capabilities over accepted observations, then package their findings
    with provenance and quality information.

Owns:
    - Checking analysis prerequisites and observation suitability.
    - Selecting the analysis scope and invoking the declared analysis
      services in the required order.
    - Coordinating timeframe/context inputs when explicitly available.
    - Combining findings without changing the domain meaning of those
      findings.
    - Returning provenance, confidence/quality metadata, limitations, and
      unresolved conflicts alongside the analysis result.

Does not own:
    - Image acquisition, OCR, visual detection, or coordinate calibration.
    - Trend, support/resistance, liquidity, momentum, or pattern algorithms.
    - Trading strategy, financial advice, order sizing, or order execution.
    - Drawing geometry, chart-object mutation, or user-interface control.

Inputs:
    Validated observation references, an explicit analysis request, and
    operation context. Unverified or stale observations are not valid input.

Outputs:
    A typed analysis result with findings, source-observation references,
    method/version provenance, quality limitations, and explicit status.
    Findings are analytical outputs, not instructions to place trades.

Dependencies:
    May call domain analysis services and declared analysis interfaces.
    Must not import concrete vision, desktop, MetaTrader, broker, storage,
    or trading adapters.

Failure boundary:
    Preserve partial results and individual capability failures. Conflicting
    findings must remain visible rather than being silently averaged or
    discarded. Cancellation and deadlines must propagate.

Acceptance criteria:
    Only validated observations are analyzed; algorithm ownership remains
    in the analysis/domain layer; every finding is traceable; no trading
    action or chart mutation can be triggered from this workflow.
"""
