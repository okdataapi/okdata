# Hongguo community feed API

> The Hongguo community's recommended feed, about 10 a page: drama-list posts and fan-made videos mixed, or one kind only, with title, text, poster, likes, comments and bookmarks, and plays and length for videos; ext.series lists the dramas each is about. A recommendation feed: starting again gives different posts. Posting times are not given here: hongguo.get.community_post has them.

Canonical page: https://okdata.online/apis/hongguo/community/posts/list/

- **Endpoint**: `GET /v1/hongguo/list/community_posts`
- **ID**: `hongguo.list.community_posts`
- **Price**: $0.06 per call · about 10 posts per page
- **Returns**: a page of about 10 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Trend research, Content research

## Price

One call costs $0.06 and returns one page of about 10 posts. Collecting 1,000 posts takes about 100 calls, $6.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `type` | string: post / video | no |  | Only drama-list posts (post) or fan-made videos (video); both when left out. The filter works within each page, so a page can come back empty while more follow. |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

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
curl "https://api.okdata.online/v1/hongguo/list/community_posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/hongguo/list/community_posts",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/hongguo/list/community_posts');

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
    "capability": "hongguo.list.community_posts"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Hongguo community feed and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "v1_96uiIFz6Uz4Xhz2WpMC9fjzKOEg",
        "url": "https://hongguoduanju.com/player/7714345386122431512",
        "type": "video",
        "title": null,
        "text": "",
        "lang": "zh",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "MS4wLjABAAAAx7",
          "username": null,
          "name": "轻装徒步",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 182300,
          "verified": true
        },
        "metrics": {
          "views": null,
          "likes": 48200,
          "comments": 1312,
          "shares": null,
          "favorites": null,
          "reposts": null
        },
        "images": null,
        "hashtags": null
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
    "capability": "hongguo.list.community_posts",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
    },
    "unavailable": {
      "metrics.views": "platform",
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

### How much does the Hongguo community feed API cost?

One call costs $0.06 and returns one page of about 10 posts. Collecting 1,000 posts takes about 100 calls, $6.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a Hongguo (Hongguo Short Drama) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Hongguo (Hongguo Short Drama); nothing is fetched with your own Hongguo (Hongguo Short Drama) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Hongguo (Hongguo Short Drama) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Hongguo (Hongguo Short Drama) endpoints

- [Hongguo series index](https://okdata.online/apis/hongguo/series/list/): $0.016 per call · about 500 results per page
- [Hongguo series by genre](https://okdata.online/apis/hongguo/categories/series/list/): $0.016 per call · about 24 results per page
- [Hongguo release calendar](https://okdata.online/apis/hongguo/releases/list/): $0.016 per call · about 100 results per page
- [Hongguo series reviews](https://okdata.online/apis/hongguo/series/reviews/list/): $0.016 per call · about 20 reviews per page
- [Hongguo episode likes and comments](https://okdata.online/apis/hongguo/episodes/metrics/): $0.0035 per call
- [Hongguo episode comments](https://okdata.online/apis/hongguo/episodes/comments/list/): $0.016 per call · about 20 comments per page
- [Hongguo related series](https://okdata.online/apis/hongguo/series/related/list/): $0.016 per call · about 16 results per page
- [Hongguo series seasons](https://okdata.online/apis/hongguo/series/seasons/list/): $0.06 per call · about 10 results per page
- [Hongguo series search](https://okdata.online/apis/hongguo/series/search/): $0.06 per call · about 10 results per page
- [Hongguo community post](https://okdata.online/apis/hongguo/community/posts/get/): $0.035 per call
- [Hongguo community comments](https://okdata.online/apis/hongguo/community/posts/comments/list/): $0.035 per call · about 10 comments per page
- [Hongguo community comment replies](https://okdata.online/apis/hongguo/community/comments/replies/list/): $0.035 per call · about 10 comments per page
- [Hongguo review and comment replies](https://okdata.online/apis/hongguo/comments/replies/list/): $0.016 per call · about 20 comments per page
- [Hongguo performer's series](https://okdata.online/apis/hongguo/performers/series/list/): $0.016 per call · about 70 results per page
- [Hongguo short-drama charts](https://okdata.online/apis/hongguo/series/trending/): $0.016 per call · about 20 results per page
- [Hongguo series details](https://okdata.online/apis/hongguo/series/get/): $0.0035 per call
- [Hongguo search suggestions](https://okdata.online/apis/hongguo/keywords/related/): $0.0035 per call · about 10 results per page
