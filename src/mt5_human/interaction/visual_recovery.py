"""Consolidation candidate; no independent recovery responsibility.

Input release and transaction cleanup belong to visual_controller and its
input adapter. Decisions to stop, resume, reconcile or retry belong to
application/recovery_workflow. This module must not implement a second
recovery state machine or perform blind retries.

Before removal or repurposing, inspect imports, tests and external references.
If a narrowly scoped recovery primitive is proven necessary, assign it to
the single existing owner rather than creating a parallel workflow.
"""