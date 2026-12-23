# Yahoo Finance quote API

> The quote for one ticker on Yahoo Finance: name, type, exchange, currency, last price and market value, with the sector and industry (ext.sector, ext.industry), P/E ratio (ext.pe_ratio) and dividend yield in percent (ext.dividend_yield) where they apply. For a crypto pair such as BTC-USD: the last price in the pair's currency and its change since the day before.

Canonical page: https://okdata.online/apis/yahoo_finance/quotes/get/

- **Endpoint**: `GET /v1/yahoo_finance/get/quote`
- **ID**: `yahoo_finance.get.quote`
- **Price**: $0.0035 per call
- **Returns**: one Quote object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring, Trend research

## Price

One call costs $0.0035 and returns one quote. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ticker as Yahoo Finance writes it: AAPL, BRK-B, 0700.HK, ^GSPC, BTC-USD, EURUSD=X. A company name is not looked up. (e.g. `AAPL`) |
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
curl -G "https://api.okdata.online/v1/yahoo_finance/get/quote" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=AAPL'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/yahoo_finance/get/quote",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "AAPL"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/yahoo_finance/get/quote');
url.searchParams.set('id', "AAPL");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "yahoo_finance.get.quote",
    "id": "AAPL"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Yahoo Finance quote and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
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
  },
  "warnings": [],
  "meta": {
    "capability": "yahoo_finance.get.quote",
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

### How much does the Yahoo Finance quote API cost?

One call costs $0.0035 and returns one quote. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Yahoo Finance account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Yahoo Finance; nothing is fetched with your own Yahoo Finance account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Yahoo Finance does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Yahoo Finance endpoints

- [Yahoo Finance price history](https://okdata.online/apis/yahoo_finance/prices/history/): $0.0035 per call · about 21 results per page
- [Yahoo Finance news for a ticker](https://okdata.online/apis/yahoo_finance/news/list/): $0.0035 per call · about 10 results per page
- [Yahoo Finance financial statements](https://okdata.online/apis/yahoo_finance/financials/list/): $0.0035 per call · about 16 results per page
- [Yahoo Finance analyst ratings](https://okdata.online/apis/yahoo_finance/analyst_ratings/list/): $0.0035 per call · about 100 results per page
- [Yahoo Finance option chain](https://okdata.online/apis/yahoo_finance/options/list/): $0.0035 per call · about 80 results per page
- [Yahoo Finance screener boards](https://okdata.online/apis/yahoo_finance/tickers/trending/): $0.0035 per call · about 10 results per page
