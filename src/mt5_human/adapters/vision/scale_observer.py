"""Consolidation candidate; no independent runtime responsibility.

The former scale-extraction description overlaps chart_scale_reader,
price_axis_reader and time_axis_reader. Do not add a second scale/OCR
pipeline here. Before removal or repurposing, inspect imports, tests and
external references. The canonical ownership is:
- price_axis_reader: visual price-axis labels and pixel positions.
- time_axis_reader: visual time-axis labels and pixel positions.
- chart_scale_reader: composition of both axis observations.
- Domain geometry: scale semantics and coordinate transformations.
"""