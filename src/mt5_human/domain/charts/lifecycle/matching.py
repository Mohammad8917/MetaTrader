"""Pure matching of intended drawing specifications to observed chart objects.

Single responsibility:
    Classify the relationship between an intended drawing and normalized
    observed chart-object candidates.

Owns:
    - Exact and tolerance-aware matching using stable identity, object type,
      anchors, geometry, and relevant semantic properties.
    - Classification as matched, mismatched, missing, duplicate, or
      ambiguous, with candidate references and reasons.
    - Applying duplicate-group results when duplicate_detection.py is
      retained as a distinct helper.

Does not own:
    - Capturing or detecting chart objects from pixels.
    - Deciding object ownership or authorization to mutate/delete.
    - Executing create/update/delete actions or coordinating recovery.
    - Persisting registry state or silently resolving ambiguous candidates.

Inputs/outputs:
    Inputs are drawing specifications, normalized observed objects,
    geometry constraints, and explicit matching tolerances. Output is a
    deterministic match classification; ambiguity remains explicit.

Dependencies:
    Drawing specifications, chart-object models, geometry, ownership facts
    as values, and the optional duplicate-grouping helper. No Application,
    Vision, platform, storage, or MetaTrader dependencies.

Acceptance criteria:
    Ambiguous candidates never authorize destructive changes; matching does
    not imply ownership; tolerances are explicit; identical inputs produce
    identical classifications.
"""
