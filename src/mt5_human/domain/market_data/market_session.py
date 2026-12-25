"""Domain representation and rules for market trading sessions.

Single responsibility:
    Represent explicit market-session schedules and determine session
    membership from supplied timezone-aware instants and calendar data.

Owns:
    - Session intervals, regular/extended-session classifications and
      explicit market-calendar identity.
    - Domain interpretation of supplied holidays, closures and exceptional
      session intervals when the relevant calendar data is available.
    - Session-boundary semantics, including daylight-saving transitions,
      without guessing missing calendar information.

Does not own:
    - Obtaining current time, waiting for session changes or scheduling jobs.
    - Generic timestamp/interval primitives; market_data/temporal.py owns them.
    - Quote/candle freshness thresholds; market_data/data_freshness.py owns
      those classifications.
    - Broker calendar downloads, exchange connectivity, data acquisition or
      persistence of calendar sources.
    - Trading authorization, order timing or order execution.

Dependencies:
    Timezone-aware temporal domain values and explicit calendar data only.
    No OS clock, broker SDK, MetaTrader API, network, Application or storage.

Acceptance criteria:
    Timezone and calendar identity are explicit; daylight-saving and
    exceptional closures are handled from supplied authoritative data;
    unknown calendar coverage remains unknown rather than being inferred.
"""
