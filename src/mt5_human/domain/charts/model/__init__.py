"""Canonical domain models for chart identity, layout, state, and subwindows.

This package owns the public model boundary only. Each model's invariants
belong to its sibling module; this package must not duplicate validation
rules or create workflow behavior.

Allowed: deliberate exports of stable immutable chart-domain value objects.
Forbidden: GUI/vision/MT5 imports, I/O, persistence, mutable global registries,
analysis algorithms, workflow orchestration, and order execution.

Importing the package must be side-effect free. Model values use explicit
units, validated identifiers, finite numeric values, and timezone-aware
timestamps wherever applicable.
"""
