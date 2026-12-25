"""Pure eligibility policy for deleting a chart object.

Single responsibility:
    Decide whether a proposed deletion is permitted from domain facts about
    object ownership, identity certainty, protection state, and request scope.

Owns:
    - Applying ownership/protection rules to a specific deletion candidate.
    - Rejecting unknown, user-owned, protected, or ambiguously matched objects
      by default.
    - Returning a typed allow/deny/indeterminate decision and reason.

Does not own:
    - Finding objects on screen, clicking delete, opening context menus, or
      sending keyboard input.
    - Workflow authorization, user confirmation collection, retries, or
      reconciliation; Application owns those sequences.
    - Persisting deletion records or claiming that deletion occurred.

Inputs/outputs:
    Inputs are a normalized object identity, ownership classification,
    protection facts, and a scoped deletion intent. Output is a pure policy
    decision; missing ownership facts produce deny/indeterminate.

Dependencies:
    Ownership policy and chart-object value objects only.

Acceptance criteria:
    Unknown and user-owned objects are protected by default; permission
    decisions are deterministic and auditable; no external side effect occurs.
"""
