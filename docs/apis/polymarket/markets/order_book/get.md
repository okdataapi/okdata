# Polymarket order book API

> The live order book of a Polymarket market's first outcome (Yes on a yes/no market), up to 20 levels a side: the outcome (symbol), the best bid and ask, the midpoint (price), and in ext the last trade price, spread, tick size, minimum order and the bids and asks as price and size. Prices run from 0 to 1; the other outcome's book mirrors this one.

Canonical page: https://okdata.online/apis/polymarket/markets/order_book/get/

- **Endpoint**: `GET /v1/polymarket/get/order_book`
- **ID**: `polymarket.get.order_book`
- **Price**: $0.005 per call
- **Returns**: one Quote object (`data.item`)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.005 and returns one quote. 1,000 lookups cost $5.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The market: its slug (a market's id from polymarket.list.markets), its numeric ID or its polymarket.com link. (e.g. `will-charlotte-hornets-win-the-2027-nba-finals`) |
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
curl -G "https://api.okdata.online/v1/polymarket/get/order_book" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=will-charlotte-hornets-win-the-2027-nba-finals'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/polymarket/get/order_book",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "will-charlotte-hornets-win-the-2027-nba-finals"},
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
const url = new URL('https://api.okdata.online/v1/polymarket/get/order_book');
url.searchParams.set('id', "will-charlotte-hornets-win-the-2027-nba-finals");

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
    "capability": "polymarket.get.order_book",
    "id": "will-charlotte-hornets-win-the-2027-nba-finals"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Polymarket order book and sum up what comes back.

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
    "capability": "polymarket.get.order_book",
    "result_status": "complete",
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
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

### How much does the Polymarket order book API cost?

One call costs $0.005 and returns one quote. 1,000 lookups cost $5.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Polymarket account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Polymarket; nothing is fetched with your own Polymarket account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Polymarket does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Polymarket endpoints

- [Polymarket events](https://okdata.online/apis/polymarket/events/list/): $0.016 per call · about 20 results per page
- [Polymarket markets](https://okdata.online/apis/polymarket/markets/list/): $0.016 per call · about 20 results per page
- [Polymarket market trades](https://okdata.online/apis/polymarket/markets/trades/list/): $0.016 per call · about 50 results per page
- [Polymarket market](https://okdata.online/apis/polymarket/markets/get/): $0.0025 per call
- [Polymarket event](https://okdata.online/apis/polymarket/events/get/): $0.0025 per call
- [Polymarket tags](https://okdata.online/apis/polymarket/tags/list/): $0.007 per call · about 50 results per page
- [Polymarket sports and leagues](https://okdata.online/apis/polymarket/sports/list/): $0.007 per call · about 500 results per page
- [Polymarket series](https://okdata.online/apis/polymarket/series/list/): $0.016 per call · about 20 results per page
