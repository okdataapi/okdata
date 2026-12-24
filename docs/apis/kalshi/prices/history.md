# Kalshi market price history API

> A Kalshi market's price candles, oldest first, in one answer: hourly bars over the last 7 days (the default), minute bars over 24 hours or daily bars over 30 days, or as many hours back as you ask. Each bar's open, high, low and close in US dollars (a Yes contract pays $1, so 0.32 reads as a 32% chance), the volume traded, and in ext the previous close, the open interest and the Yes bid and ask when the bar ended. A bar without trades has no open, high, low or close, but still the bid and ask. Who traded is never given.

Canonical page: https://okdata.online/apis/kalshi/prices/history/

- **Endpoint**: `GET /v1/kalshi/history/prices`
- **ID**: `kalshi.history.prices`
- **Price**: $0.016 per call · about 168 results per page
- **Returns**: a page of about 168 results (`data.items`, PricePoint objects)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.016 and returns one page of about 168 results. Collecting 1,000 results takes about 6 calls, $0.096 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The market's ticker as Kalshi writes it, such as KXSB-27-SF (San Francisco to win the 2027 pro football championship). (e.g. `KXSB-27-SF`) |
| `by` | string: 1h / 1m / 1d | no | `1h` | One bar an hour (the default), a minute or a day. |
| `hours` | integer | no |  | How many hours back, up to 2160 (90 days), or 72 for minute bars. Left out: 24 for minute bars, 168 (7 days) for hourly and 720 (30 days) for daily ones. (e.g. `168`) |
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
curl -G "https://api.okdata.online/v1/kalshi/history/prices" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=KXSB-27-SF'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/kalshi/history/prices",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "KXSB-27-SF"},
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
const url = new URL('https://api.okdata.online/v1/kalshi/history/prices');
url.searchParams.set('id', "KXSB-27-SF");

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
    "capability": "kalshi.history.prices",
    "id": "KXSB-27-SF"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Kalshi market price history and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "symbol": "KXSB-27-SF",
        "name": null,
        "at": "2026-12-23T03:00:00Z",
        "price": 0.32,
        "open": 0.32,
        "high": 0.32,
        "low": 0.31,
        "volume": 11270.87,
        "side": null,
        "currency": "USD"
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
    "capability": "kalshi.history.prices",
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

### How much does the Kalshi market price history API cost?

One call costs $0.016 and returns one page of about 168 results. Collecting 1,000 results takes about 6 calls, $0.096 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.016.

### Do I need a Kalshi account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Kalshi; nothing is fetched with your own Kalshi account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Kalshi does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).
