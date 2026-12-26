"""Unit-test boundary for cross-model instrument metadata compatibility.

Planned assertions:
- SymbolSpecification and BrokerConstraints identify the same instrument.
- Price units, precision and tick semantics are mutually compatible.
- Contradictory or impossible cross-model facts are rejected.
- Missing/unverified source facts produce indeterminate outcomes, not guesses.
- Field-level validation remains with each canonical model.

This file currently defines test scope only; no tests are implemented.
"""