"""Pure cross-model compatibility rules for instrument metadata.

Single responsibility:
    Evaluate invariants that require both a canonical SymbolSpecification
    and source-labelled BrokerConstraints, but cannot be owned by either
    model independently.

Owns:
    - Confirming that both inputs refer to the same canonical instrument.
    - Checking compatible price units, precision and tick semantics across
      intrinsic specification and broker-supplied restrictions.
    - Detecting contradictory, impossible or mutually incompatible facts.
    - Returning deterministic valid/invalid/indeterminate findings with
      reasons; missing source facts remain indeterminate.

Does not own:
    - Field-level invariants already owned by SymbolSpecification or
      BrokerConstraints.
    - Acquiring, guessing, refreshing or persisting metadata.
    - Broker connectivity, account state, order validation or execution.
    - Risk appetite, trade recommendations or UI interaction.

Dependencies:
    Domain instrument value objects only. No Ports, Application, adapters,
    network, clock, storage or MetaTrader types.

Acceptance:
    The policy is pure and deterministic; incompatible metadata is rejected
    or marked indeterminate; no source fact is synthesized; no order action
    is expressible.
"""