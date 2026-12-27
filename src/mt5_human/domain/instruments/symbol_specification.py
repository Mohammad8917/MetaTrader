"""Canonical intrinsic instrument identity and price-specification semantics.

Owns the Domain meaning and field-level invariants for instrument identity,
displayed digits/precision, point size, tick size, tick value, contract units
and their explicit units. These are distinct facts and must never be inferred
from one another. The model does not acquire metadata or declare its source
verified; neutral source/provenance and authority states belong to
contracts/instruments.py and approved observation/configuration adapters.
Broker-specific restrictions remain in BrokerConstraints.
"""
