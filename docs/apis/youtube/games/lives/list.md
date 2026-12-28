# A YouTube game's live streams API

> The streams live now for one game on YouTube, up to 50, in YouTube's order: the stream's title, link and thumbnail, viewers now (metrics.viewers; ext.viewers_rounded is true when YouTube shows only a rounded figure) and the channel streaming it: its ID, handle, name and whether it is verified, with its link in ext.channel_url. The game is its YouTube page or channel ID, as youtube.trending.games gives it. YouTube shows no start time here.

Canonical page: https://okdata.online/apis/youtube/games/lives/list/

- **Endpoint**: `GET /v1/youtube/list/game_lives`
- **ID**: `youtube.list.game_lives`
- **Price**: $0.06 per call · about 50 results per page
- **Returns**: a page of about 50 results (`data.items`, LiveRoom objects)
- **Status**: preview
- **Good for**: Creator discovery, Trend research

## Price

One call costs $0.06 and returns one page of about 50 results. Collecting 1,000 results takes about 20 calls, $1.20 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The game's YouTube page (url on youtube.trending.games, such as https://www.youtube.com/gtavi) or its channel ID, starting with UC. (e.g. `https://www.youtube.com/gtavi`) |
| `country` | string | no |  | Whose streams, by country: a two-letter code such as US or JP; US when left out. Another country gives other streams in another order. (e.g. `US`) |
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
curl -G "https://api.okdata.online/v1/youtube/list/game_lives" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=https://www.youtube.com/gtavi'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/youtube/list/game_lives",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "https://www.youtube.com/gtavi"},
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
const url = new URL('https://api.okdata.online/v1/youtube/list/game_lives');
url.searchParams.set('id', "https://www.youtube.com/gtavi");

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
    "capability": "youtube.list.game_lives",
    "id": "https://www.youtube.com/gtavi"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use A YouTube game's live streams and tell me whether it is live now, how many people are watching and since when.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "80017709309",
        "url": "https://live.douyin.com/80017709309",
        "status": "live",
        "title": "冬季露营装备专场",
        "category": null,
        "cover_url": "https://cdn.example.com/live/cover.jpg",
        "host": {
          "id": "UCa1b2c3d4e5f6g7h8i9j0kL",
          "username": "@trailkit",
          "name": "Trail Kit",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 412000,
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
    "capability": "youtube.list.game_lives",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### How much does the A YouTube game's live streams API cost?

One call costs $0.06 and returns one page of about 50 results. Collecting 1,000 results takes about 20 calls, $1.20 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a YouTube account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from YouTube; nothing is fetched with your own YouTube account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if YouTube does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More YouTube endpoints

- [YouTube video search](https://okdata.online/apis/youtube/videos/search/): $0.005 per call · about 20 videos per page
- [YouTube video detail](https://okdata.online/apis/youtube/videos/get/): $0.005 per call
- [YouTube video comments](https://okdata.online/apis/youtube/videos/comments/list/): $0.0025 per call · about 20 comments per page
- [YouTube video transcript](https://okdata.online/apis/youtube/videos/transcript/get/): $0.005 per call
- [YouTube comment replies](https://okdata.online/apis/youtube/comments/replies/list/): $0.0025 per call · about 10 comments per page
- [YouTube channel posts](https://okdata.online/apis/youtube/channels/posts/list/): $0.005 per call · about 10 posts per page
- [YouTube post detail](https://okdata.online/apis/youtube/posts/get/): $0.0025 per call
- [YouTube channel profile](https://okdata.online/apis/youtube/channels/get/): $0.005 per call
- [YouTube channel search](https://okdata.online/apis/youtube/channels/search/): $0.005 per call · about 20 accounts per page
- [YouTube channel videos](https://okdata.online/apis/youtube/channels/videos/list/): $0.0025 per call · about 30 videos per page
- [YouTube Shorts search](https://okdata.online/apis/youtube/shorts/search/): $0.0025 per call · about 50 posts per page
- [YouTube channel playlists](https://okdata.online/apis/youtube/channels/playlists/list/): $0.0025 per call · about 30 results per page
- [YouTube playlist videos](https://okdata.online/apis/youtube/playlists/videos/list/): $0.0025 per call · about 100 videos per page
- [YouTube related videos](https://okdata.online/apis/youtube/videos/related/list/): $0.0025 per call · about 20 posts per page
- [YouTube search suggestions](https://okdata.online/apis/youtube/suggestions/list/): $0.0025 per call · about 14 board entries per page
- [YouTube channel live streams](https://okdata.online/apis/youtube/channels/lives/list/): $0.0025 per call · about 30 posts per page
- [YouTube channel post comments](https://okdata.online/apis/youtube/posts/comments/list/): $0.0025 per call · about 20 comments per page
- [YouTube channel post comment replies](https://okdata.online/apis/youtube/posts/comments/replies/list/): $0.0025 per call · about 10 comments per page
- [YouTube recommended Shorts](https://okdata.online/apis/youtube/shorts/recommended/list/): $0.0025 per call · about 10 posts per page
- [YouTube top games](https://okdata.online/apis/youtube/games/trending/): $0.06 per call · about 50 board entries per page
- [YouTube Music charts](https://okdata.online/apis/youtube/music/charts/list/): $0.06 per call · about 20 results per page
- [YouTube Music new releases](https://okdata.online/apis/youtube/music/releases/list/): $0.06 per call · about 50 results per page
- [YouTube hashtag videos](https://okdata.online/apis/youtube/hashtags/videos/list/): $0.0025 per call · about 36 videos per page
- [Search inside a YouTube channel](https://okdata.online/apis/youtube/channels/videos/search/): $0.0025 per call · about 30 videos per page
- [YouTube trending Shorts](https://okdata.online/apis/youtube/shorts/trending/): $0.005 per call · about 35 posts per page
