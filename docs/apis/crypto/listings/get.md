# Token exchange listings API

> Whether a token has launched and trades, and up to 20 exchanges that list it (ext.exchanges, with their number in values.exchange_count), by the project's name or the token's symbol. values.status is post once it trades; a token that does not trade yet is not found.

Canonical page: https://okdata.online/apis/crypto/listings/get/

- **Endpoint**: `GET /v1/crypto/get/listings`
- **ID**: `crypto.get.listings`
- **Price**: $0.022 per call
- **Returns**: one FinancialReport object (`data.item`)
- **Status**: preview
- **Good for**: Trend research, Competitor monitoring

## Price

One call costs $0.022 and returns one financial_report. 1,000 lookups cost $22.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The project's name or the token's symbol: monad, bitcoin, ARB. (e.g. `monad`) |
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
curl -G "https://api.okdata.online/v1/crypto/get/listings" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=monad'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/crypto/get/listings",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "monad"},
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
const url = new URL('https://api.okdata.online/v1/crypto/get/listings');
url.searchParams.set('id', "monad");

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
    "capability": "crypto.get.listings",
    "id": "monad"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Token exchange listings and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "symbol": "ARB",
      "report": "supply",
      "name": null,
      "period": null,
      "period_end": "2026-12-22",
      "currency": null,
      "values": {
        "circulating_supply": 7205169062,
        "total_supply": 10000000000,
        "max_supply": 10000000000
      },
      "summary": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "crypto.get.listings",
    "result_status": "complete",
    "billing": {
      "amount": "0.022",
      "currency": "USD",
      "balance_after": "9.978"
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

### How much does the Token exchange listings API cost?

One call costs $0.022 and returns one financial_report. 1,000 lookups cost $22.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Crypto account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Crypto; nothing is fetched with your own Crypto account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Crypto does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Crypto endpoints

- [Token price](https://okdata.online/apis/crypto/quotes/get/): $0.0035 per call
- [Token price history](https://okdata.online/apis/crypto/prices/history/): $0.0035 per call · about 30 results per page
- [Token rankings](https://okdata.online/apis/crypto/tokens/trending/): $0.022 per call · about 20 results per page
- [Token supply](https://okdata.online/apis/crypto/supply/get/): $0.022 per call
- [Crypto news](https://okdata.online/apis/crypto/news/list/): $0.012 per call · about 20 results per page
- [Token supply history](https://okdata.online/apis/crypto/supply/history/): $0.022 per call · about 90 results per page
