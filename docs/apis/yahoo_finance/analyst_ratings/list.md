# Yahoo Finance analyst ratings API

> Analysts' view of a ticker on Yahoo Finance: first how many firms rate it strong buy, buy, hold, sell and strong sell, this month and the 3 before (report recommendations), then each upgrade, downgrade or reiteration, newest first (report rating_change): the firm, the action, the old and new grade and the price targets.

Canonical page: https://okdata.online/apis/yahoo_finance/analyst_ratings/list/

- **Endpoint**: `GET /v1/yahoo_finance/list/analyst_ratings`
- **ID**: `yahoo_finance.list.analyst_ratings`
- **Price**: $0.0035 per call · about 100 results per page
- **Returns**: a page of about 100 results (`data.items`, FinancialReport objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Trend research

## Price

One call costs $0.0035 and returns one page of about 100 results. Collecting 1,000 results takes about 10 calls, $0.035 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ticker as Yahoo Finance writes it: AAPL, BRK-B, 0700.HK, ^GSPC, BTC-USD, EURUSD=X. A company name is not looked up. (e.g. `AAPL`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [FinancialReport](https://okdata.online/docs/objects/financial_report/).

| Field | Type | Description |
|---|---|---|
| `symbol` | string | The ticker; for a token, its symbol or the project's name. |
| `report` | string | What the figures are: income_statement, balance_sheet or cash_flow; a statistics section (valuation, ratios, dividends…); earnings; recommendations or rating_change; ownership or holder; supply or listings for a token. |
| `name` | string \| null | Who the row comes from when that is not the company: the analyst firm of a rating change, the institution of a holding. |
| `period` | string \| null | The period as the source labels it: 12M or 3M for a statement, Dec 2025 for a quarter, 0m for this month and -1m for the one before for recommendations. |
| `period_end` | string \| null | The last day of the period, or the date of a report or filing (YYYY-MM-DD); for a rating change, when it was made (ISO 8601 in UTC). |
| `currency` | string \| null | ISO 4217 currency code of the amounts. |
| `values` | object | The figures, by name, as numbers where they are numbers (percentages as 34.2 for 34.2%) and as text otherwise; each endpoint lists its names. |
| `summary` | string \| null | A sentence that sums the figures up, where the source gives one. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/yahoo_finance/list/analyst_ratings" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=AAPL'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/yahoo_finance/list/analyst_ratings",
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
const url = new URL('https://api.okdata.online/v1/yahoo_finance/list/analyst_ratings');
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
    "capability": "yahoo_finance.list.analyst_ratings",
    "id": "AAPL"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Yahoo Finance analyst ratings and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "symbol": "AAPL",
        "report": "income_statement",
        "name": null,
        "period": "12M",
        "period_end": "2026-09-30",
        "currency": "USD",
        "values": {
          "totalRevenue": 416161000000,
          "netIncome": 112010000000
        },
        "summary": null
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
    "capability": "yahoo_finance.list.analyst_ratings",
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

### How much does the Yahoo Finance analyst ratings API cost?

One call costs $0.0035 and returns one page of about 100 results. Collecting 1,000 results takes about 10 calls, $0.035 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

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
- [Yahoo Finance option chain](https://okdata.online/apis/yahoo_finance/options/list/): $0.0035 per call · about 80 results per page
- [Yahoo Finance screener boards](https://okdata.online/apis/yahoo_finance/tickers/trending/): $0.0035 per call · about 10 results per page
