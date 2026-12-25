"""Pure domain policies for chart-object identity and lifecycle state.

This package contains deterministic rules over already-normalized chart
observations and drawing specifications. It does not observe the terminal,
execute UI actions, persist records, or coordinate workflows.

Allowed dependencies are chart-domain models, drawing specifications,
geometry value objects, and other pure domain policies. Platform, vision,
application, storage, broker, and MetaTrader dependencies are forbidden.

Importing this package must be side-effect free. Application workflows own
sequencing and recovery; visual adapters own image detection and interaction.
"""
