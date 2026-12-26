"""Integration-test boundary for non-secret user-supplied broker profile metadata.

Planned assertions:
- Display identity, region, timezone/calendar reference and symbol naming
  conventions are normalized from explicit configuration.
- Configuration provenance/version is preserved.
- Credentials, account identifiers, balances and connectivity are rejected
  or excluded.
- Missing timezone/calendar data is not guessed.

This is not a broker-login or account-context integration test. The file
currently defines test scope only; no tests are implemented.
"""