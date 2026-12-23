# Twitch streamer live status API

> Whether a Twitch streamer is live right now, by handle: people watching now, the stream's title, game (Twitch's category), tags and start time, and the streamer's name, avatar and followers. A streamer who is not live answers with status offline and the title and start time of the last stream.

Canonical page: https://okdata.online/apis/twitch/live/users/get/

- **Endpoint**: `GET /v1/twitch/live/users/get`
- **ID**: `twitch.live.users.get`
- **Price**: $0.005 per call
- **Returns**: one LiveRoom object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring, Creator discovery

## Price

One call costs $0.005 and returns one live_room. 1,000 lookups cost $5.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `username` | string | yes |  | The Twitch handle (login): the part after twitch.tv/, with or without @. (e.g. `bobross`) |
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
curl -G "https://api.okdata.online/v1/twitch/live/users/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'username=bobross'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/twitch/live/users/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"username": "bobross"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["status"], row["title"], row["metrics"]["viewers"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/twitch/live/users/get');
url.searchParams.set('username', "bobross");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.status, row.title, row.metrics.viewers);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "twitch.live.users.get",
    "username": "bobross"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Twitch streamer live status and tell me whether it is live now, how many people are watching and since when.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "321451958240",
      "url": "https://www.twitch.tv/trailkit",
      "status": "live",
      "title": "Winter camping, packing the sled",
      "category": "Travel & Outdoors",
      "cover_url": null,
      "host": {
        "id": "105458682",
        "username": "trailkit",
        "name": "TrailKit",
        "avatar_url": "https://static-cdn.jtvnw.net/jtv_user_pictures/trailkit-profile_image-150x150.jpeg",
        "followers": 182300,
        "verified": null
      },
      "started_at": "2026-11-19T01:37:37Z",
      "rank": null,
      "metrics": {
        "viewers": 805,
        "total_viewers": null,
        "likes": null,
        "heat": null,
        "products": null
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "twitch.live.users.get",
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

### How much does the Twitch streamer live status API cost?

One call costs $0.005 and returns one live_room. 1,000 lookups cost $5.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Twitch account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Twitch; nothing is fetched with your own Twitch account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Twitch does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Twitch endpoints

- [Twitch clip detail](https://okdata.online/apis/twitch/clips/get/): $0.005 per call
- [Twitch channel clips](https://okdata.online/apis/twitch/users/clips/list/): $0.0035 per call · about 10 posts per page
- [Twitch live streams in a category](https://okdata.online/apis/twitch/categories/streams/list/): $0.0035 per call · about 10 results per page
- [Twitch top categories](https://okdata.online/apis/twitch/categories/trending/): $0.0035 per call · about 10 board entries per page
- [Twitch top live streams](https://okdata.online/apis/twitch/streams/trending/): $0.0035 per call · about 10 results per page
