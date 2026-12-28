# Weibo live room API

> One Weibo live room by its ID (from weibo.list.live_rooms) or link: title, cover, whether it is live (status; Weibo's own state, scheduled, live or ended, in ext.state), when it started (for a scheduled one the announced time, in ext.scheduled_at) and ended, views added up since the start (metrics.total_viewers, not the number watching now), likes, and the host's name, UID, avatar, followers and verification; ext has comments, reposts, the post the stream went out with, the picture size, the stream links (FLV and HLS) while it is live and the replay (HLS) when the host kept one.

Canonical page: https://okdata.online/apis/weibo/live/rooms/get/

- **Endpoint**: `GET /v1/weibo/get/live_room`
- **ID**: `weibo.get.live_room`
- **Price**: $0.035 per call
- **Returns**: one LiveRoom object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring, Creator discovery

## Price

One call costs $0.035 and returns one live_room. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The room ID, such as 1022:2321325379672191402030 (from weibo.list.live_rooms), or the room link (weibo.com/l/wblive/p/show/1022:…). (e.g. `1022:2321325379672191402030`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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
curl -G "https://api.okdata.online/v1/weibo/get/live_room" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1022:2321325379672191402030'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/weibo/get/live_room",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1022:2321325379672191402030"},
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
const url = new URL('https://api.okdata.online/v1/weibo/get/live_room');
url.searchParams.set('id', "1022:2321325379672191402030");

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
    "capability": "weibo.get.live_room",
    "id": "1022:2321325379672191402030"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Weibo live room and tell me whether it is live now, how many people are watching and since when.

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
        "id": "1234567890",
        "username": null,
        "name": "轻装户外官方",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "followers": 532000,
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
    "capability": "weibo.get.live_room",
    "result_status": "complete",
    "billing": {
      "amount": "0.035",
      "currency": "USD",
      "balance_after": "9.965"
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

### How much does the Weibo live room API cost?

One call costs $0.035 and returns one live_room. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Weibo account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Weibo; nothing is fetched with your own Weibo account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Weibo does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Weibo endpoints

- [Weibo post search](https://okdata.online/apis/weibo/posts/search/): $0.0025 per call · about 10 posts per page
- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/): $0.0025 per call · about 50 board entries per page
- [Weibo account profile](https://okdata.online/apis/weibo/users/get/): $0.0025 per call
- [Weibo post detail](https://okdata.online/apis/weibo/posts/get/): $0.0025 per call
- [Weibo post comments](https://okdata.online/apis/weibo/posts/comments/list/): $0.0025 per call · about 20 comments per page
- [Weibo comment replies](https://okdata.online/apis/weibo/comments/replies/list/): $0.0025 per call · about 20 comments per page
- [Weibo account posts](https://okdata.online/apis/weibo/users/posts/list/): $0.0025 per call · about 20 posts per page
- [Weibo account search](https://okdata.online/apis/weibo/users/search/): $0.0025 per call · about 20 accounts per page
- [Weibo account videos](https://okdata.online/apis/weibo/users/videos/list/): $0.0025 per call · about 20 videos per page
- [Weibo video transcript](https://okdata.online/apis/weibo/videos/transcript/get/): $0.06 per call
- [Weibo topic search](https://okdata.online/apis/weibo/topics/search/): $0.0025 per call · about 20 results per page
- [Weibo post reposts](https://okdata.online/apis/weibo/posts/reposts/list/): $0.0025 per call · about 20 posts per page
- [Weibo post search by date](https://okdata.online/apis/weibo/posts/timerange/search/): $0.0025 per call · about 10 posts per page
- [Weibo post video and image files](https://okdata.online/apis/weibo/posts/media/get/): $0.0025 per call
- [Weibo category boards](https://okdata.online/apis/weibo/hotspots/list/): $0.0025 per call · about 50 board entries per page
- [Weibo AI search answer](https://okdata.online/apis/weibo/ai_answers/get/): $0.0025 per call
- [Weibo search inside an account](https://okdata.online/apis/weibo/users/posts/search/): $0.0025 per call · about 48 posts per page
- [Weibo hot posts board](https://okdata.online/apis/weibo/posts/trending/): $0.0025 per call · about 20 posts per page
- [Weibo account articles](https://okdata.online/apis/weibo/users/articles/list/): $0.0025 per call · about 10 articles per page
- [A Weibo account's video collections](https://okdata.online/apis/weibo/users/collections/list/): $0.0025 per call · about 20 results per page
- [Videos in a Weibo collection](https://okdata.online/apis/weibo/collections/videos/list/): $0.0025 per call · about 20 videos per page
- [Weibo home feed](https://okdata.online/apis/weibo/home/posts/list/): $0.0025 per call · about 10 posts per page
- [Weibo's featured videos](https://okdata.online/apis/weibo/videos/featured/list/): $0.0025 per call · about 10 posts per page
- [Weibo searches related to a keyword](https://okdata.online/apis/weibo/keywords/related/): $0.0025 per call · about 50 results per page
- [Weibo picture search](https://okdata.online/apis/weibo/images/search/): $0.0025 per call · about 20 results per page
- [A Weibo account's photos](https://okdata.online/apis/weibo/users/photos/list/): $0.0025 per call · about 20 results per page
- [Weibo video search](https://okdata.online/apis/weibo/videos/search/): $0.0025 per call · about 10 videos per page
- [Weibo's video channels](https://okdata.online/apis/weibo/videos/channels/list/): $0.007 per call · about 95 results per page
- [Videos in a Weibo video channel](https://okdata.online/apis/weibo/channels/videos/list/): $0.0025 per call · about 20 videos per page
- [A Weibo account's audio posts](https://okdata.online/apis/weibo/users/audios/list/): $0.0025 per call · about 20 posts per page
- [The super topic about a Weibo account](https://okdata.online/apis/weibo/users/super_topic/get/): $0.0025 per call
- [Weibo live rooms now](https://okdata.online/apis/weibo/live/rooms/list/): $0.06 per call · about 50 results per page
- [Weibo article](https://okdata.online/apis/weibo/articles/get/): $0.035 per call
- [Weibo hot searches of today](https://okdata.online/apis/weibo/trends/today/list/): $0.0025 per call · about 50 board entries per page
- [Weibo hot search record](https://okdata.online/apis/weibo/trends/get/): $0.035 per call
- [Weibo's daily brief of hot searches](https://okdata.online/apis/weibo/trends/briefs/list/): $0.0025 per call · about 20 results per page
- [Weibo topic numbers](https://okdata.online/apis/weibo/topics/get/): $0.035 per call
- [Weibo topic over time](https://okdata.online/apis/weibo/topics/history/): $0.06 per call
- [Weibo keyword volume](https://okdata.online/apis/weibo/keywords/metrics/): $0.035 per call
- [Weibo keyword over time](https://okdata.online/apis/weibo/keywords/history/): $0.06 per call
- [A public figure's Weibo AI search index](https://okdata.online/apis/weibo/ai_search/index/history/): $0.012 per call
- [Weibo AI search related questions](https://okdata.online/apis/weibo/questions/related/): $0.0025 per call · about 3 results per page
