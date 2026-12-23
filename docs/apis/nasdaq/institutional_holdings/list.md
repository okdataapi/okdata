# Nasdaq institutional holdings API

> Institutional ownership of a US-listed company on Nasdaq: first the totals (report ownership): the percent of shares institutions hold, shares outstanding and held, the value held in US dollars, and how many holders increased, decreased, kept, opened or closed a position, with the shares involved. Then the 20 largest institutional holders (report holder): each fund or firm with its shares, the change since its previous report, the value in US dollars and the date the holding is as of in period_end.

Canonical page: https://okdata.online/apis/nasdaq/institutional_holdings/list/

- **Endpoint**: `GET /v1/nasdaq/list/institutional_holdings`
- **ID**: `nasdaq.list.institutional_holdings`
- **Price**: $0.016 per call · about 21 results per page
- **Returns**: a page of about 21 results (`data.items`, FinancialReport objects)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.016 and returns one page of about 21 results. Collecting 1,000 results takes about 48 calls, $0.768 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | A US-listed ticker: AAPL, MSFT, BRK.B. A company name is not looked up. (e.g. `AAPL`) |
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
curl -G "https://api.okdata.online/v1/nasdaq/list/institutional_holdings" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=AAPL'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/nasdaq/list/institutional_holdings",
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
const url = new URL('https://api.okdata.online/v1/nasdaq/list/institutional_holdings');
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
    "capability": "nasdaq.list.institutional_holdings",
    "id": "AAPL"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Nasdaq institutional holdings and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "symbol": "AAPL",
        "report": "holder",
        "name": "Example Capital Management LLC",
        "period": null,
        "period_end": "2026-09-30",
        "currency": "USD",
        "values": {
          "shares": 1520000000,
          "change_shares": 4100000,
          "change_pct": 0.27,
          "value_usd": 414000000000
        },
        "summary": null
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
    "capability": "nasdaq.list.institutional_holdings",
    "result_status": "complete",
    "billing": {
      "amount": "0.016",
      "currency": "USD",
      "balance_after": "9.984"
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

### How much does the Nasdaq institutional holdings API cost?

One call costs $0.016 and returns one page of about 21 results. Collecting 1,000 results takes about 48 calls, $0.768 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.016.

### Do I need a Nasdaq account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Nasdaq; nothing is fetched with your own Nasdaq account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Nasdaq does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Nasdaq endpoints

- [Nasdaq earnings per share](https://okdata.online/apis/nasdaq/earnings/list/): $0.016 per call · about 8 results per page
