# Polymarket market trades API

> A Polymarket market's latest trades, newest first: when, buy or sell, the outcome, the price (the chance it implies) and the shares, with the amount in US dollars (ext.amount_usd). Who traded is never given.

Canonical page: https://okdata.online/apis/polymarket/markets/trades/list/

- **Endpoint**: `GET /v1/polymarket/list/trades`
- **ID**: `polymarket.list.trades`
- **Price**: $0.016 per call · about 50 results per page
- **Returns**: a page of about 50 results (`data.items`, PricePoint objects)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.016 and returns one page of about 50 results. Collecting 1,000 results takes about 20 calls, $0.32 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The market: its slug (a market's id from polymarket.list.markets), its 0x condition ID or its polymarket.com link. (e.g. `will-charlotte-hornets-win-the-2027-nba-finals`) |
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
curl -G "https://api.okdata.online/v1/polymarket/list/trades" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=will-charlotte-hornets-win-the-2027-nba-finals'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/polymarket/list/trades",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "will-charlotte-hornets-win-the-2027-nba-finals"},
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
const url = new URL('https://api.okdata.online/v1/polymarket/list/trades');
url.searchParams.set('id', "will-charlotte-hornets-win-the-2027-nba-finals");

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
    "capability": "polymarket.list.trades",
    "id": "will-charlotte-hornets-win-the-2027-nba-finals"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Polymarket market trades and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "symbol": "will-it-snow-in-denver-on-christmas-day",
        "name": "Yes",
        "at": "2026-12-22T03:58:12Z",
        "price": 0.41,
        "open": null,
        "high": null,
        "low": null,
        "volume": 250,
        "side": "buy",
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
    "capability": "polymarket.list.trades",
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

### How much does the Polymarket market trades API cost?

One call costs $0.016 and returns one page of about 50 results. Collecting 1,000 results takes about 20 calls, $0.32 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.016.

### Do I need a Polymarket account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Polymarket; nothing is fetched with your own Polymarket account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Polymarket does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Polymarket endpoints

- [Polymarket events](https://okdata.online/apis/polymarket/events/list/): $0.016 per call · about 20 results per page
- [Polymarket markets](https://okdata.online/apis/polymarket/markets/list/): $0.016 per call · about 20 results per page
- [Polymarket market](https://okdata.online/apis/polymarket/markets/get/): $0.0025 per call
- [Polymarket order book](https://okdata.online/apis/polymarket/markets/order_book/get/): $0.005 per call
- [Polymarket event](https://okdata.online/apis/polymarket/events/get/): $0.0025 per call
- [Polymarket tags](https://okdata.online/apis/polymarket/tags/list/): $0.007 per call · about 50 results per page
- [Polymarket sports and leagues](https://okdata.online/apis/polymarket/sports/list/): $0.007 per call · about 500 results per page
- [Polymarket series](https://okdata.online/apis/polymarket/series/list/): $0.016 per call · about 20 results per page
