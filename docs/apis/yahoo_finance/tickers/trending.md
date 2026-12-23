# Yahoo Finance screener boards API

> A Yahoo Finance board, in its order: today's top gainers (the default), losers or most active stocks, other stock screens, crypto, mutual fund and private company lists. Each entry's price, change, volume and market value, with the P/E ratio (ext.pe_ratio) and 52-week range (ext.fifty_two_week_range) where given.

Canonical page: https://okdata.online/apis/yahoo_finance/tickers/trending/

- **Endpoint**: `GET /v1/yahoo_finance/trending/tickers`
- **ID**: `yahoo_finance.trending.tickers`
- **Price**: $0.0035 per call · about 10 results per page
- **Returns**: a page of about 10 results (`data.items`, Quote objects)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.0035 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $0.35 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `board` | string: day_gainers / day_losers / most_actives / most_shorted_stocks / undervalued_growth_stocks / growth_technology_stocks / aggressive_small_caps / small_cap_gainers / all_cryptocurrencies_us / day_gainers_cryptocurrencies / day_losers_cryptocurrencies / most_actives_cryptocurrencies / top_mutual_funds / day_gainers_mutual_funds / portfolio_anchors / solid_large_growth_funds / solid_midcap_growth_funds / conservative_foreign_funds / high_yield_bond / highest_valuation_private_company / week_gainers_private_company / recently_funded_private_company / most_funded_private_company | no | `day_gainers` | Which board: day_gainers (the default), day_losers, most_actives, most_shorted_stocks, undervalued_growth_stocks, growth_technology_stocks, aggressive_small_caps, small_cap_gainers; crypto: all_cryptocurrencies_us, day_gainers_cryptocurrencies, day_losers_cryptocurrencies, most_actives_cryptocurrencies; funds: top_mutual_funds, day_gainers_mutual_funds, portfolio_anchors, solid_large_growth_funds, solid_midcap_growth_funds, conservative_foreign_funds, high_yield_bond; private companies: highest_valuation_private_company, week_gainers_private_company, recently_funded_private_company, most_funded_private_company. |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Quote](https://okdata.online/docs/objects/quote/).

| Field | Type | Description |
|---|---|---|
| `id` | string \| null | What to pass to the platform's other endpoints: the ticker on Yahoo Finance; for a token, its id (bitcoin, usd-coin), where given. |
| `rank` | integer \| null | Position in a ranking or list, from 1; null for a lookup. |
| `symbol` | string | The ticker, contract or token symbol. |
| `name` | string \| null | The name: the company, fund or token; for an option contract, the underlying, expiry, strike and call or put. |
| `type` | string \| null | equity, etf, mutualfund, index, cryptocurrency…; call or put for an option contract. |
| `exchange` | string \| null | Where it trades, as the platform names it. |
| `currency` | string \| null | ISO 4217 currency code of the prices. |
| `price` | number \| null | The last price, in currency. |
| `change` | number \| null | Change since the previous close, in currency. |
| `change_pct` | number \| null | The same change in percent (1.5 is 1.5%). |
| `bid` | number \| null | The best bid, where given. |
| `ask` | number \| null | The best ask, where given. |
| `volume` | number \| null | Units traded today: shares or contracts; for a token, the value traded in the last 24 hours, in currency. |
| `market_cap` | number \| null | Market value, in currency. |
| `at` | string \| null | When the price is from, ISO 8601 in UTC, where given. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/yahoo_finance/trending/tickers" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/yahoo_finance/trending/tickers",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/yahoo_finance/trending/tickers');

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "yahoo_finance.trending.tickers"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Yahoo Finance screener boards and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "AAPL",
        "rank": null,
        "symbol": "AAPL",
        "name": "Apple Inc.",
        "type": "equity",
        "exchange": "NasdaqGS",
        "currency": "USD",
        "price": 272.41,
        "change": 3.12,
        "change_pct": 1.16,
        "bid": null,
        "ask": null,
        "volume": 48210400,
        "market_cap": 4048000000000,
        "at": null
      }
    ]
  },
  "page": {
    "next_cursor": "c1.k3Vq9TzR0bYw2LmXe8NdPa",
    "cursor_expires_at": "2026-11-12T08:00:00Z",
    "has_more": true,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "yahoo_finance.trending.tickers",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
    },
    "unavailable": {},
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Yahoo Finance screener boards API cost?

One call costs $0.0035 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $0.35 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Yahoo Finance account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Yahoo Finance; nothing is fetched with your own Yahoo Finance account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Yahoo Finance does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Yahoo Finance endpoints

- [Yahoo Finance quote](https://okdata.online/apis/yahoo_finance/quotes/get/): $0.0035 per call
- [Yahoo Finance price history](https://okdata.online/apis/yahoo_finance/prices/history/): $0.0035 per call · about 21 results per page
- [Yahoo Finance news for a ticker](https://okdata.online/apis/yahoo_finance/news/list/): $0.0035 per call · about 10 results per page
- [Yahoo Finance financial statements](https://okdata.online/apis/yahoo_finance/financials/list/): $0.0035 per call · about 16 results per page
- [Yahoo Finance analyst ratings](https://okdata.online/apis/yahoo_finance/analyst_ratings/list/): $0.0035 per call · about 100 results per page
- [Yahoo Finance option chain](https://okdata.online/apis/yahoo_finance/options/list/): $0.0035 per call · about 80 results per page
