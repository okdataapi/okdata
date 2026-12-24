# Kalshi API

> The US-regulated prediction market: a market's price history in minute, hourly or daily bars, with the Yes bid and ask, the volume traded and open interest. Who traded is never given.

Canonical page: https://okdata.online/apis/kalshi/

1 endpoint, $0.016 per call. Region: Global. No Kalshi login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Kalshi market price history](https://okdata.online/apis/kalshi/prices/history/) | `kalshi.history.prices` | PricePoint[] | $0.016 per call · about 168 results per page |

## Good for

- Trend research: `kalshi.history.prices`
