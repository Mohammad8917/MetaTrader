"""Canonical platform-neutral drawing-tool schemas and anchor contracts.

Single responsibility:
    Define the stable Domain schema for each drawing tool: canonical
    identifier, family, anchor roles/cardinality/order, required parameters,
    static semantic properties and declarative references to applicable
    shared geometric constraints.

Owns:
    - Canonical tool-kind identifiers and immutable specification structures.
    - Required/optional anchor roles, order, count and coordinate-space
      requirements, including whether each anchor requires tick alignment
      and a declarative reference to the permitted tool-family policy.
    - Static property schemas/defaults and declarative constraint references.
    - Domain-side operation requirements as declarations only; these do not
      assert that an MT5 build supports create/select/edit/delete.
    - Specification versioning and schema-level consistency.

Does not own:
    - Family-specific geometric algorithms, execution of tick quantization or
      evaluation of shared geometric predicates; family modules and
      constraints.py own those separately.
    - Catalog registration/lookup (drawing_tool_catalog.py owns composition).
    - Build-specific capability evidence, vendor mapping, toolbar selection,
      UI execution, screenshot verification, persistence or market signals.

Boundary:
    A specification describes what a tool means and requires. The catalog
    composes specifications. The MetaTrader adapter reports actual
    per-build/per-operation support. No declaration here proves availability.

Dependencies:
    Domain geometry and drawing primitives only. No adapters, Vision,
    Application, storage or MetaTrader SDK.

Status:
    This file currently contains documentation only; no executable schema
    or validation behavior is implemented here.
"""
