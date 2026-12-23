# Instagram Reels using a track API

> The Reels that use one audio track, by its audio ID (music.audio_id of a Reel, as in instagram.com/reels/audio/<ID>/) or the audio page link, 12 a page: caption, plays, likes, comments, length and the account.

Canonical page: https://okdata.online/apis/instagram/music/reels/list/

- **Endpoint**: `GET /v1/instagram/list/audio_reels`
- **ID**: `instagram.list.audio_reels`
- **Price**: $0.0025 per call · about 12 posts per page
- **Returns**: a page of about 12 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Trend research, Content research

## Price

One call costs $0.0025 and returns one page of about 12 posts. Collecting 1,000 posts takes about 84 calls, $0.21 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The audio ID (digits). Give id or url. (e.g. `28373637802328796`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://www.instagram.com/reels/audio/28373637802328796/`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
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
curl -G "https://api.okdata.online/v1/instagram/list/audio_reels" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=28373637802328796'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/instagram/list/audio_reels",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "28373637802328796"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["id"], row["metrics"]["likes"], row["text"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/instagram/list/audio_reels');
url.searchParams.set('id', "28373637802328796");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "instagram.list.audio_reels",
    "id": "28373637802328796"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Instagram Reels using a track and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "DeCPVhERA8e",
        "url": "https://www.instagram.com/p/DeCPVhERA8e/",
        "type": "video",
        "title": null,
        "text": "Two nights, one backpack: the full camping kit. #camping #gear",
        "lang": null,
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "528817151",
          "username": "trailkit",
          "name": "Trail Kit",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 182300,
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
        "images": [
          "https://scontent.cdninstagram.example.com/DeCPVhERA8e.jpg"
        ],
        "hashtags": [
          "camping",
          "gear"
        ]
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
    "capability": "instagram.list.audio_reels",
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

### How much does the Instagram Reels using a track API cost?

One call costs $0.0025 and returns one page of about 12 posts. Collecting 1,000 posts takes about 84 calls, $0.21 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a Instagram account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Instagram; nothing is fetched with your own Instagram account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Instagram does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Instagram endpoints

- [Instagram account profile](https://okdata.online/apis/instagram/users/get/): $0.005 per call
- [Instagram account posts](https://okdata.online/apis/instagram/users/posts/list/): $0.005 per call · about 12 posts per page
- [Instagram post detail](https://okdata.online/apis/instagram/posts/get/): $0.005 per call
- [Instagram post comments](https://okdata.online/apis/instagram/posts/comments/list/): $0.005 per call · about 15 comments per page
- [Instagram comment replies](https://okdata.online/apis/instagram/comments/replies/list/): $0.005 per call · about 15 comments per page
- [Instagram hashtag posts](https://okdata.online/apis/instagram/hashtags/posts/list/): $0.005 per call · about 10 posts per page
- [Instagram reel transcript](https://okdata.online/apis/instagram/posts/transcript/get/): $0.005 per call
- [Instagram account search](https://okdata.online/apis/instagram/users/search/): $0.0025 per call · about 20 accounts per page
- [Instagram post and reel files](https://okdata.online/apis/instagram/posts/media/get/): $0.005 per call
- [Instagram Reels search](https://okdata.online/apis/instagram/reels/search/): $0.022 per call · about 20 posts per page
- [Instagram hashtag search](https://okdata.online/apis/instagram/hashtags/search/): $0.005 per call · about 55 results per page
- [Instagram posts at a place](https://okdata.online/apis/instagram/locations/posts/list/): $0.0025 per call · about 12 posts per page
- [Instagram place detail](https://okdata.online/apis/instagram/locations/get/): $0.0025 per call
- [Instagram related accounts](https://okdata.online/apis/instagram/users/related/): $0.005 per call · about 80 accounts per page
- [Instagram account stories](https://okdata.online/apis/instagram/users/stories/list/): $0.005 per call · about 10 posts per page
- [Instagram posts tagging an account](https://okdata.online/apis/instagram/users/tagged_posts/list/): $0.005 per call · about 20 posts per page
- [Instagram recommended Reels](https://okdata.online/apis/instagram/reels/recommended/list/): $0.0025 per call · about 10 posts per page
- [Instagram account reposts](https://okdata.online/apis/instagram/users/reposts/list/): $0.0025 per call · about 12 posts per page
- [Instagram story highlights](https://okdata.online/apis/instagram/users/highlights/list/): $0.0035 per call · about 10 results per page
- [Instagram stories in a highlight](https://okdata.online/apis/instagram/highlights/stories/list/): $0.0025 per call · about 10 posts per page
- [Instagram cities in a country](https://okdata.online/apis/instagram/cities/list/): $0.0025 per call · about 96 results per page
- [Instagram places in a city](https://okdata.online/apis/instagram/cities/locations/list/): $0.0025 per call · about 96 results per page
- [Instagram places nearby](https://okdata.online/apis/instagram/locations/related/): $0.0025 per call · about 20 results per page
- [Instagram place search](https://okdata.online/apis/instagram/locations/search/): $0.005 per call · about 30 results per page
- [Instagram music search](https://okdata.online/apis/instagram/music/search/): $0.005 per call · about 10 results per page
- [Instagram Explore posts](https://okdata.online/apis/instagram/explore/posts/list/): $0.0025 per call · about 12 posts per page
- [Instagram account engagement](https://okdata.online/apis/instagram/users/metrics/): $0.0025 per call
- [Instagram post search](https://okdata.online/apis/instagram/posts/search/): $0.022 per call · about 20 posts per page
