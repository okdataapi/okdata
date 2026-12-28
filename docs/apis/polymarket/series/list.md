# Polymarket series API

> Polymarket's event series, such as a league or a market that opens again every day, up to 20 a page (a short page is not the last): the slug (id), title, the description where there is one, and in ext Polymarket's numeric ID, how often a new event opens (ext.frequency: daily, weekly or monthly), the status (open or closed), whether it is shown (ext.active), its picture, and the traded value and liquidity in US dollars where Polymarket gives them (ext.volume, ext.liquidity).

Canonical page: https://okdata.online/apis/polymarket/series/list/

- **Endpoint**: `GET /v1/polymarket/list/series`
- **ID**: `polymarket.list.series`
- **Price**: $0.016 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, Topic objects)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.016 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.80 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Topic](https://okdata.online/docs/objects/topic/).

| Field | Type | Description |
|---|---|---|
| `id` | string | ID; pass it as is to the endpoints that take one. |
| `name` | string | Name of the topic. |
| `url` | string \| null | Link to the topic page. |
| `description` | string \| null | What the topic page says it is about; null when it says nothing. |
| `metrics` | TopicMetrics | Counts at fetch time. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/polymarket/list/series" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/polymarket/list/series",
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
const url = new URL('https://api.okdata.online/v1/polymarket/list/series');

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
    "capability": "polymarket.list.series"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Polymarket series and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": null,
        "name": null,
        "url": null,
        "description": null,
        "metrics": {
          "views": null,
          "posts": null
        }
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
    "capability": "polymarket.list.series",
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

### How much does the Polymarket series API cost?

One call costs $0.016 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.80 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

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
- [Polymarket market trades](https://okdata.online/apis/polymarket/markets/trades/list/): $0.016 per call · about 50 results per page
- [Polymarket market](https://okdata.online/apis/polymarket/markets/get/): $0.0025 per call
- [Polymarket order book](https://okdata.online/apis/polymarket/markets/order_book/get/): $0.005 per call
- [Polymarket event](https://okdata.online/apis/polymarket/events/get/): $0.0025 per call
- [Polymarket tags](https://okdata.online/apis/polymarket/tags/list/): $0.007 per call · about 50 results per page
- [Polymarket sports and leagues](https://okdata.online/apis/polymarket/sports/list/): $0.007 per call · about 500 results per page
