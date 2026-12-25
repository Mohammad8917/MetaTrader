"""Pure chart geometry value types, calibration, scales, and transforms.

This package defines mathematical and semantic chart-coordinate rules over
validated inputs. It does not discover screen regions, capture images,
control zoom/scroll, or dispatch pointer actions.

Allowed dependencies are chart-domain models, instrument constraints, and
standard numeric/time value types. Vision, Application, platform, storage,
broker, and MetaTrader dependencies are forbidden.

Screen pixels, logical chart coordinates, prices, and timestamps must remain
distinct typed spaces with explicit units. Price precision uses instrument
tick-size/digits semantics; timestamps are timezone-aware.
"""
