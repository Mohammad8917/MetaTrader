"""Pure policy for agreement and conflict among aligned timeframe findings.

Single responsibility:
    Classify agreement, divergence and unresolved conflict among already
    analyzed and temporally aligned timeframe findings under explicit,
    versioned timeframe-role and precedence rules.

Owns:
    - Applying declared timeframe roles and precedence policy.
    - Classifying agreement, contradiction, neutral and insufficient evidence.
    - Explaining which findings agree or conflict and why.
    - Preserving unresolved conflicts rather than forcing a single conclusion.

Does not own:
    - Candle/window alignment; multi_timeframe_alignment.py owns that.
    - Aggregate membership/completeness; multi_timeframe.py owns that.
    - Producing individual timeframe findings or orchestrating analysis.
    - Trading decisions, order execution or automatic risk-taking.

Dependencies:
    Domain finding and multi-timeframe aggregate models plus explicit policy
    value objects only. No adapters, I/O, Application or storage.

Acceptance criteria:
    Precedence is explicit and reviewable; confidence is not treated as
    certainty; contradictory evidence is retained; missing evidence never
    becomes agreement by default.
"""