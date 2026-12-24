# Odysee live now API

> The channels live on Odysee now, most viewers first, 20 a page: rank, the channel (its @name and ID), viewers now, when the stream started, whether it needs a membership or password (ext.protected), the stream's HLS playlist (ext.stream_url) and its page. Odysee gives no stream title here.

Canonical page: https://okdata.online/apis/odysee/streams/trending/

- **Endpoint**: `GET /v1/odysee/trending/streams`
- **ID**: `odysee.trending.streams`
- **Price**: $0.028 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, LiveRoom objects)
- **Status**: preview
- **Good for**: Trend research, Creator discovery

## Price

One call costs $0.028 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $1.40 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [LiveRoom](https://okdata.online/docs/objects/live_room/).

| Field | Type | Description |
|---|---|---|
| `id` | string \| null | The room's ID; the endpoints that read a room take it. Null where the platform names no room: an account that is not live, or a board entry that links to the host only. |
| `url` | string \| null | The room's web page; null where the platform gives the room none. |
| `status` | string | live: streaming now. offline: not streaming (the other fields then describe the last session, where the platform still shows it). |
| `title` | string \| null | The room's title as the host set it. |
| `category` | string \| null | The room's category or game, in the platform's words (Twitch's game, Bilibili's area); null where the platform gives none. |
| `cover_url` | string \| null | Cover image. |
| `host` | AccountRef | The host's public account. |
| `started_at` | string \| null | When the current (or last) session started, ISO 8601 in UTC. |
| `rank` | integer \| null | Place on the board, from 1; null outside boards. |
| `metrics` | LiveMetrics | Room-level counts at fetch time; a count the platform does not show is null. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/odysee/trending/streams" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/odysee/trending/streams",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["status"], row["title"], row["metrics"]["viewers"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/odysee/trending/streams');

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.status, row.title, row.metrics.viewers);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "odysee.trending.streams"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Odysee live now and tell me whether it is live now, how many people are watching and since when.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "d826937ad9bf3b7991eada5034c4612389583bc1",
        "url": "https://odysee.com/@lbry:3f/livestream:d",
        "status": "live",
        "title": null,
        "category": null,
        "cover_url": null,
        "host": {
          "id": "3fda836a92faaceedfe398225fb9b2ee2ed1f01a",
          "username": "@lbry",
          "name": "@lbry",
          "avatar_url": null,
          "followers": null,
          "verified": null
        },
        "started_at": "2026-12-21T20:08:15Z",
        "rank": 1,
        "metrics": {
          "viewers": 5133,
          "total_viewers": 100000,
          "likes": 274097,
          "heat": null,
          "products": 349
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
    "capability": "odysee.trending.streams",
    "result_status": "complete",
    "billing": {
      "amount": "0.028",
      "currency": "USD",
      "balance_after": "9.972"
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

### How much does the Odysee live now API cost?

One call costs $0.028 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $1.40 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.028.

### Do I need a Odysee account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Odysee; nothing is fetched with your own Odysee account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Odysee does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Odysee endpoints

- [Odysee videos by tag](https://okdata.online/apis/odysee/tags/videos/list/): $0.0035 per call · about 20 videos per page
- [Odysee video search](https://okdata.online/apis/odysee/videos/search/): $0.0035 per call · about 20 videos per page
- [Odysee trending videos](https://okdata.online/apis/odysee/videos/trending/): $0.0035 per call · about 20 videos per page
- [An Odysee channel's videos](https://okdata.online/apis/odysee/channels/videos/list/): $0.075 per call · about 20 videos per page
- [Odysee videos by category](https://okdata.online/apis/odysee/categories/videos/list/): $0.028 per call · about 20 videos per page
- [Odysee channel search](https://okdata.online/apis/odysee/channels/search/): $0.028 per call · about 20 accounts per page
- [Odysee related videos](https://okdata.online/apis/odysee/videos/related/): $0.045 per call · about 30 videos per page
- [Odysee video details](https://okdata.online/apis/odysee/videos/get/): $0.0025 per call
