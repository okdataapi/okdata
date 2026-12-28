# Polymarket market API

> One Polymarket market: the question, its full resolution rules (description), status, each outcome's price (the chance the market gives it), the best bid and ask, last trade price and spread (ext), value traded all time and in the last 24 hours, liquidity, and the start and end dates.

Canonical page: https://okdata.online/apis/polymarket/markets/get/

- **Endpoint**: `GET /v1/polymarket/get/market`
- **ID**: `polymarket.get.market`
- **Price**: $0.0025 per call
- **Returns**: one PredictionMarket object (`data.item`)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.0025 and returns one prediction_market. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The market: its slug (a market's id from polymarket.list.markets), its numeric ID or its polymarket.com link. (e.g. `will-charlotte-hornets-win-the-2027-nba-finals`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [PredictionMarket](https://okdata.online/docs/objects/prediction_market/).

| Field | Type | Description |
|---|---|---|
| `id` | string | The slug; a market's goes to polymarket.list.trades. |
| `url` | string \| null | The page. |
| `title` | string | The question, or the name of the event. |
| `description` | string \| null | How it resolves, as the platform describes it. |
| `status` | string \| null | open (still trading) or closed. |
| `outcomes` | Outcome[] | Each outcome and its price; an event lists its markets' outcomes, up to 10 markets. |
| `winning_outcome` | string \| null | The outcome it resolved to, once closed. |
| `market_count` | integer \| null | How many markets an event groups; null for a market. |
| `volume` | number \| null | Traded value, all time, in US dollars. |
| `volume_24h` | number \| null | Traded value in the last 24 hours, in US dollars. |
| `liquidity` | number \| null | Liquidity on the order book, in US dollars. |
| `open_interest` | number \| null | Value of the shares held open, in US dollars, where given. |
| `tags` | string[] | The platform's tags. |
| `event_id` | string \| null | For a market, the event it belongs to (its slug). |
| `image_url` | string \| null | Its image. |
| `start_at` | string \| null | When trading opened, ISO 8601 in UTC. |
| `end_at` | string \| null | When it is due to end, ISO 8601 in UTC. |
| `closed_at` | string \| null | When it closed, ISO 8601 in UTC. |
| `created_at` | string \| null | When it was created, ISO 8601 in UTC. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/polymarket/get/market" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=will-charlotte-hornets-win-the-2027-nba-finals'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/polymarket/get/market",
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
const url = new URL('https://api.okdata.online/v1/polymarket/get/market');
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
    "capability": "polymarket.get.market",
    "id": "will-charlotte-hornets-win-the-2027-nba-finals"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Polymarket market and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "will-it-snow-in-denver-on-christmas-day",
      "url": "https://polymarket.com/event/will-it-snow-in-denver-on-christmas-day",
      "title": "Will it snow in Denver on Christmas Day?",
      "description": "This market will resolve to \"Yes\" if measurable snow falls at Denver International Airport on December 25.",
      "status": "open",
      "outcomes": [
        {
          "label": "Yes",
          "price": 0.41,
          "market_id": null,
          "market_title": null
        }
      ],
      "winning_outcome": null,
      "market_count": null,
      "volume": 1284530.5,
      "volume_24h": 40210.75,
      "liquidity": 52300.2,
      "open_interest": null,
      "tags": [
        "Weather"
      ],
      "event_id": "will-it-snow-in-denver-on-christmas-day",
      "image_url": null,
      "start_at": "2026-12-01T17:00:00Z",
      "end_at": "2026-12-26T05:00:00Z",
      "closed_at": null,
      "created_at": "2026-11-30T21:14:09Z"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "polymarket.get.market",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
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

### How much does the Polymarket market API cost?

One call costs $0.0025 and returns one prediction_market. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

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
- [Polymarket order book](https://okdata.online/apis/polymarket/markets/order_book/get/): $0.005 per call
- [Polymarket event](https://okdata.online/apis/polymarket/events/get/): $0.0025 per call
- [Polymarket tags](https://okdata.online/apis/polymarket/tags/list/): $0.007 per call · about 50 results per page
- [Polymarket sports and leagues](https://okdata.online/apis/polymarket/sports/list/): $0.007 per call · about 500 results per page
- [Polymarket series](https://okdata.online/apis/polymarket/series/list/): $0.016 per call · about 20 results per page
