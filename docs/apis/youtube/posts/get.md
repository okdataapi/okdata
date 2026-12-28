# YouTube post detail API

> One channel post (once a Community post) by ID or link: text, channel, pictures, likes, the video it shares (ext.video_id, its cover in images), and roughly when it was posted.

Canonical page: https://okdata.online/apis/youtube/posts/get/

- **Endpoint**: `GET /v1/youtube/get/post`
- **ID**: `youtube.get.post`
- **Price**: $0.0025 per call
- **Returns**: one Post object (`data.item`)
- **Status**: stable
- **Good for**: Content research, Competitor monitoring

## Price

One call costs $0.0025 and returns one post. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The post ID, starting with Ug (what follows /post/ in its link). Give id or url. (e.g. `Ugkx-7xgRw-Uc9lRS3_2RvS2zASPTZOFtIlw`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://www.youtube.com/post/Ugkx-7xgRw-Uc9lRS3_2RvS2zASPTZOFtIlw`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Post](https://okdata.online/docs/objects/post/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Post ID on the platform. |
| `url` | string | Link to the post. |
| `type` | string | What kind of post it is. |
| `title` | string \| null | Title, where the platform has one (videos, notes, articles). |
| `text` | string | Caption, body or description as plain text; articles come as Markdown. |
| `lang` | string \| null | Language code, as reported or detected. |
| `published_at` | string \| null | When it was published, ISO 8601 in UTC; null only where the platform gives no time (wechat_mp.articles.metrics, wechat_channels.videos.metrics, youtube.channels.videos.list with type=short) or left it out of an answer (youtube.videos.get now and then), then listed in meta.unavailable. Never an empty string. |
| `author` | AccountRef | Who posted it. |
| `metrics` | Metrics | Counts at fetch time; a count the platform hides is null. |
| `images` | string[] \| null | Image URLs for image posts and notes. |
| `hashtags` | string[] \| null | Hashtags or topics, without the # sign. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/youtube/get/post" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=Ugkx-7xgRw-Uc9lRS3_2RvS2zASPTZOFtIlw'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/youtube/get/post",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "Ugkx-7xgRw-Uc9lRS3_2RvS2zASPTZOFtIlw"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["id"], row["metrics"]["likes"], row["text"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/youtube/get/post');
url.searchParams.set('id', "Ugkx-7xgRw-Uc9lRS3_2RvS2zASPTZOFtIlw");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "youtube.get.post",
    "id": "Ugkx-7xgRw-Uc9lRS3_2RvS2zASPTZOFtIlw"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use YouTube post detail and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "Zx3kP9vQm2A",
      "url": "https://www.youtube.com/watch?v=Zx3kP9vQm2A",
      "type": "video",
      "title": "Two nights, one backpack: my full camping kit",
      "text": "What I packed, what I would leave at home, and what it all weighs.",
      "lang": "en",
      "published_at": "2026-11-02T09:30:00Z",
      "author": {
        "id": "UCa1b2c3d4e5f6g7h8i9j0kL",
        "username": "@trailkit",
        "name": "Trail Kit",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "followers": 412000,
        "verified": true
      },
      "metrics": {
        "views": 1250000,
        "likes": 48200,
        "comments": 1312,
        "shares": null,
        "favorites": null,
        "reposts": null
      },
      "images": null,
      "hashtags": [
        "camping"
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "youtube.get.post",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
    },
    "unavailable": {
      "metrics.shares": "platform",
      "metrics.favorites": "platform",
      "metrics.reposts": "platform"
    },
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the YouTube post detail API cost?

One call costs $0.0025 and returns one post. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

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
- [A YouTube game's live streams](https://okdata.online/apis/youtube/games/lives/list/): $0.06 per call · about 50 results per page
- [YouTube Music charts](https://okdata.online/apis/youtube/music/charts/list/): $0.06 per call · about 20 results per page
- [YouTube Music new releases](https://okdata.online/apis/youtube/music/releases/list/): $0.06 per call · about 50 results per page
- [YouTube hashtag videos](https://okdata.online/apis/youtube/hashtags/videos/list/): $0.0025 per call · about 36 videos per page
- [Search inside a YouTube channel](https://okdata.online/apis/youtube/channels/videos/search/): $0.0025 per call · about 30 videos per page
- [YouTube trending Shorts](https://okdata.online/apis/youtube/shorts/trending/): $0.005 per call · about 35 posts per page
