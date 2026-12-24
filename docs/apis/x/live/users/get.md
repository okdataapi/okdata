# X account live status API

> Whether an X account is broadcasting live right now, by handle. When it is: the broadcast ID and link, its title, when it started and how many are watching. An account that is not live answers with status offline.

Canonical page: https://okdata.online/apis/x/live/users/get/

- **Endpoint**: `GET /v1/x/get/user_live`
- **ID**: `x.get.user_live`
- **Price**: $0.0025 per call
- **Returns**: one LiveRoom object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.0025 and returns one live_room. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `username` | string | yes |  | The X handle, with or without @. (e.g. `NASA`) |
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
curl -G "https://api.okdata.online/v1/x/get/user_live" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'username=NASA'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/x/get/user_live",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"username": "NASA"},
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
const url = new URL('https://api.okdata.online/v1/x/get/user_live');
url.searchParams.set('username', "NASA");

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
    "capability": "x.get.user_live",
    "username": "NASA"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use X account live status and tell me whether it is live now, how many people are watching and since when.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "80017709309",
      "url": "https://live.douyin.com/80017709309",
      "status": "live",
      "title": "冬季露营装备专场",
      "category": null,
      "cover_url": "https://cdn.example.com/live/cover.jpg",
      "host": {
        "id": "1450012345678901248",
        "username": "trailkit",
        "name": "Trail Kit",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "followers": 18230,
        "verified": true
      },
      "started_at": "2026-11-19T01:12:00Z",
      "rank": null,
      "metrics": {
        "viewers": 5133,
        "total_viewers": 100000,
        "likes": 274097,
        "heat": null,
        "products": 349
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "x.get.user_live",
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

### How much does the X account live status API cost?

One call costs $0.0025 and returns one live_room. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a X (Twitter) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from X (Twitter); nothing is fetched with your own X (Twitter) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if X (Twitter) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More X (Twitter) endpoints

- [X post detail](https://okdata.online/apis/x/posts/get/): $0.0025 per call
- [X post search](https://okdata.online/apis/x/posts/search/): $0.006 per call · about 20 posts per page
- [X account profile](https://okdata.online/apis/x/users/get/): $0.0025 per account · at most $0.25 per call
- [X account posts](https://okdata.online/apis/x/users/posts/list/): $0.0025 per call · about 20 posts per page
- [X post replies](https://okdata.online/apis/x/posts/replies/list/): $0.0035 per call · about 35 posts per page
- [X post quotes](https://okdata.online/apis/x/posts/quotes/list/): $0.00033 per post · at most $0.0066 per call
- [X article](https://okdata.online/apis/x/posts/article/get/): $0.0025 per call
- [X thread](https://okdata.online/apis/x/threads/posts/list/): $0.005 per call · about 100 posts per page
- [X account search](https://okdata.online/apis/x/users/search/): $0.00044 per account · at most $0.0088 per call
- [X account mentions](https://okdata.online/apis/x/users/mentions/list/): $0.00033 per post · at most $0.0066 per call
- [X list posts](https://okdata.online/apis/x/lists/posts/list/): $0.0035 per call · about 100 posts per page
- [X community profile](https://okdata.online/apis/x/communities/get/): $0.0025 per call
- [X community posts](https://okdata.online/apis/x/communities/posts/list/): $0.00033 per post · at most $0.0066 per call
- [X community search](https://okdata.online/apis/x/communities/search/): $0.0025 per call · about 20 results per page
- [X account reposts](https://okdata.online/apis/x/users/reposts/list/): $0.0025 per call · about 20 posts per page
- [X video transcript](https://okdata.online/apis/x/posts/transcript/get/): $0.06 per call
- [X account media posts](https://okdata.online/apis/x/users/media/list/): $0.0035 per call · about 20 posts per page
- [X account replies](https://okdata.online/apis/x/users/replies/list/): $0.0035 per call · about 20 posts per page
- [X list details](https://okdata.online/apis/x/lists/get/): $0.035 per call
- [X top accounts board](https://okdata.online/apis/x/users/trending/): $0.022 per call · about 20 accounts per page
- [X most viewed posts of the week](https://okdata.online/apis/x/posts/trending/): $0.0035 per call · about 20 posts per page
