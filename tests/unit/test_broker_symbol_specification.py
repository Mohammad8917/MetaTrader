"""Unit-test boundary for source-labelled instrument specification mapping.

Planned assertions:
- Canonical identity, digits, point/tick size, tick value and units are mapped
  without precision loss.
- Configured/user-supplied facts remain distinguishable from verified facts.
- Missing, stale, contradictory and unit-ambiguous fields remain explicit.
- Broker-specific restrictions are not copied into SymbolSpecification.
- No broker login, account data or hidden terminal channel is involved.

This file currently defines test scope only; no tests are implemented.
"""