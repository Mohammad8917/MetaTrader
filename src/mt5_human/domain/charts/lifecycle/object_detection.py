"""Domain validation of structured chart-object detection results.

Single responsibility:
    Validate and normalize the semantic shape of object descriptions that
    have already been detected by the Vision layer.

Owns:
    - Checking that detected object descriptors contain valid object types,
      required anchors, finite values, explicit units, and valid identity
      metadata.
    - Classifying descriptors as valid, incomplete, inconsistent, or
      unsupported before domain matching consumes them.
    - Preserving source and confidence metadata without inventing facts.

Does not own:
    - Detecting objects in screenshots, image segmentation, OCR, template
      matching, or pixel processing; those belong to Vision adapters.
    - Matching detected objects to intended drawings, assigning ownership,
      or authorizing mutation.
    - Reading MT5 object APIs or querying terminal internals.

Inputs/outputs:
    Inputs are structured detection results and chart/instrument constraints.
    Outputs are validated normalized descriptors or explicit validation
    failures; invalid descriptors are not silently repaired.

Dependencies:
    Chart-object models, drawing types, geometry, and instrument constraints
    only. No image, GUI, Application, storage, or MetaTrader SDK imports.

Acceptance criteria:
    This module never reads an image; invalid units/non-finite values and
    incomplete anchors are rejected; provenance and uncertainty are retained.
"""
