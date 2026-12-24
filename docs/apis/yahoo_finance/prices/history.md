# Yahoo Finance price history API

> A ticker's price history on Yahoo Finance, oldest first: each bar's open, high, low, close and volume, with dividends (ext.dividends) and splits (ext.stock_splits) on the days they happened. Minute bars reach back about 7 days, 5 to 30 minute bars about 60 days and hourly bars about 2 years.

Canonical page: https://okdata.online/apis/yahoo_finance/prices/history/

- **Endpoint**: `GET /v1/yahoo_finance/history/prices`
- **ID**: `yahoo_finance.history.prices`
- **Price**: $0.0035 per call · about 21 results per page
- **Returns**: a page of about 21 results (`data.items`, PricePoint objects)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.0035 and returns one page of about 21 results. Collecting 1,000 results takes about 48 calls, $0.168 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ticker as Yahoo Finance writes it: AAPL, BRK-B, 0700.HK, ^GSPC, BTC-USD, EURUSD=X. A company name is not looked up. (e.g. `AAPL`) |
| `period` | string: 1mo / 5d / 1d / 3mo / 6mo / 1y / 2y / 5y / 10y / ytd / max | no | `1mo` | How far back: 1 month (the default), 1 or 5 days, 3 or 6 months, 1, 2, 5 or 10 years, the year to date, or everything. |
| `by` | string: 1d / 1wk / 1mo / 1h / 30m / 15m / 5m / 1m | no | `1d` | One bar a day (the default), week, month, hour, or 30, 15, 5 or 1 minutes. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [PricePoint](https://okdata.online/docs/objects/price_point/).

| Field | Type | Description |
|---|---|---|
| `symbol` | string | What is priced: the ticker or token symbol, the market of a prediction-market trade (its slug), or the model of a second-hand trade (its ID, or its name where the page gives no ID). |
| `name` | string \| null | For a prediction-market trade, the outcome traded; for a second-hand trade, the condition grade and specs of the unit. |
| `at` | string | The start of the bar, the moment of the price, or when the trade happened, ISO 8601 in UTC. |
| `price` | number \| null | The close of the bar, the price at that moment, or the price of the trade. |
| `open` | number \| null | The open of the bar. |
| `high` | number \| null | The high of the bar. |
| `low` | number \| null | The low of the bar. |
| `volume` | number \| null | Units traded in the bar, or the size of the trade. |
| `side` | string \| null | buy or sell, for a trade. |
| `currency` | string \| null | ISO 4217 currency code of the prices, where known. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/yahoo_finance/history/prices" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=AAPL'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/yahoo_finance/history/prices",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "AAPL"},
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
const url = new URL('https://api.okdata.online/v1/yahoo_finance/history/prices');
url.searchParams.set('id', "AAPL");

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
    "capability": "yahoo_finance.history.prices",
    "id": "AAPL"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Yahoo Finance price history and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "symbol": "AAPL",
        "name": null,
        "at": "2026-12-21T14:30:00Z",
        "price": 272.41,
        "open": 269.85,
        "high": 273.02,
        "low": 268.9,
        "volume": 48210400,
        "side": null,
        "currency": null
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "yahoo_finance.history.prices",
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

### How much does the Yahoo Finance price history API cost?

One call costs $0.0035 and returns one page of about 21 results. Collecting 1,000 results takes about 48 calls, $0.168 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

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
- [Yahoo Finance news for a ticker](https://okdata.online/apis/yahoo_finance/news/list/): $0.0035 per call · about 10 results per page
- [Yahoo Finance financial statements](https://okdata.online/apis/yahoo_finance/financials/list/): $0.0035 per call · about 16 results per page
- [Yahoo Finance analyst ratings](https://okdata.online/apis/yahoo_finance/analyst_ratings/list/): $0.0035 per call · about 100 results per page
- [Yahoo Finance option chain](https://okdata.online/apis/yahoo_finance/options/list/): $0.0035 per call · about 80 results per page
- [Yahoo Finance screener boards](https://okdata.online/apis/yahoo_finance/tickers/trending/): $0.0035 per call · about 10 results per page
