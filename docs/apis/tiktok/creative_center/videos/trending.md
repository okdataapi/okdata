# TikTok top videos board (US) API

> TikTok Creative Center's board of the 100 most watched videos in the US for a day or a week, 50 a page, by views, engagement rate or 6-second view rate, for all videos or one content category: each video's link, caption, author and their followers, and the views in the period; ext has the rank, the engagement and 6-second view rates, the views without paid promotion, the lifetime figures and the content labels. A day's board comes out about three days later and a week's (ending on a Sunday) about a week later; the newest out is the one returned, its date in ext.board.

Canonical page: https://okdata.online/apis/tiktok/creative_center/videos/trending/

- **Endpoint**: `GET /v1/tiktok/trending/creative_center_videos`
- **ID**: `tiktok.trending.creative_center_videos`
- **Price**: $0.0025 per call · about 50 videos per page
- **Returns**: a page of about 50 videos (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Trend research, Content research, Ad intelligence

## Price

One call costs $0.0025 and returns one page of about 50 videos. Collecting 1,000 videos takes about 20 calls, $0.05 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `period` | string: day / week | no | `day` | The board: a day's (the default) or a week's. |
| `sort` | string: views / engagement / completion | no | `views` | Rank by views (the default), engagement rate or 6-second view rate. |
| `category` | string: animals / beauty / fashion / entertainment / games / education / sports / talent / family / food / vlog / society / lifestyle / vehicles / tech | no |  | Only videos of one content category. Leave out for all. |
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
curl "https://api.okdata.online/v1/tiktok/trending/creative_center_videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/tiktok/trending/creative_center_videos",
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
const url = new URL('https://api.okdata.online/v1/tiktok/trending/creative_center_videos');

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
    "capability": "tiktok.trending.creative_center_videos"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use TikTok top videos board (US) and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7305085486984858894",
        "url": "https://www.tiktok.com/@trailkit/video/7305085486984858894",
        "type": "video",
        "title": null,
        "text": "Everything I packed for two nights in the hills #camping #gear",
        "lang": "en",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "6812345678901234567",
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
          "shares": 2210,
          "favorites": 9650,
          "reposts": null
        },
        "images": null,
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
    "capability": "tiktok.trending.creative_center_videos",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
    },
    "unavailable": {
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

### How much does the TikTok top videos board (US) API cost?

One call costs $0.0025 and returns one page of about 50 videos. Collecting 1,000 videos takes about 20 calls, $0.05 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a TikTok account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from TikTok; nothing is fetched with your own TikTok account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if TikTok does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More TikTok endpoints

- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/): $0.0025 per call · about 30 videos per page
- [TikTok video detail](https://okdata.online/apis/tiktok/videos/get/): $0.0025 per call
- [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/): $0.0025 per call · about 50 comments per page
- [TikTok account profile](https://okdata.online/apis/tiktok/users/get/): $0.0025 per call
- [TikTok Ads Library search](https://okdata.online/apis/tiktok/ads/search/): $0.005 per call · about 12 ads per page
- [TikTok Creative Center top ads](https://okdata.online/apis/tiktok/creative_center/ads/search/): $0.0025 per call · about 20 ads per page
- [TikTok Shop product search](https://okdata.online/apis/tiktok/shop/products/search/): $0.005 per call · about 30 products per page
- [TikTok Shop product detail](https://okdata.online/apis/tiktok/shop/products/get/): $0.005 per call
- [TikTok Shop product reviews](https://okdata.online/apis/tiktok/shop/products/reviews/list/): $0.005 per call · about 20 reviews per page
- [TikTok video transcript](https://okdata.online/apis/tiktok/videos/transcript/get/): $0.0025 per call
- [TikTok comment replies](https://okdata.online/apis/tiktok/comments/replies/list/): $0.0025 per call · about 20 comments per page
- [TikTok account search](https://okdata.online/apis/tiktok/users/search/): $0.0025 per call · about 30 accounts per page
- [TikTok account videos](https://okdata.online/apis/tiktok/users/videos/list/): $0.0025 per call · about 10 videos per page
- [TikTok Creative Center top ad](https://okdata.online/apis/tiktok/creative_center/ads/get/): $0.0025 per call
- [TikTok Shop seller products](https://okdata.online/apis/tiktok/shop/sellers/products/list/): $0.0025 per call · about 20 products per page
- [TikTok Shop seller ID from a store link](https://okdata.online/apis/tiktok/shop/sellers/resolve/): $0.0025 per call
- [TikTok hashtag videos](https://okdata.online/apis/tiktok/hashtags/videos/list/): $0.0035 per call · about 20 videos per page
- [TikTok hashtag detail](https://okdata.online/apis/tiktok/hashtags/get/): $0.0025 per call
- [TikTok account reposts](https://okdata.online/apis/tiktok/users/reposts/list/): $0.0025 per call · about 30 posts per page
- [TikTok account playlists](https://okdata.online/apis/tiktok/users/playlists/list/): $0.0025 per call · about 30 results per page
- [TikTok playlist videos](https://okdata.online/apis/tiktok/playlists/videos/list/): $0.0025 per call · about 30 videos per page
- [TikTok LIVE search](https://okdata.online/apis/tiktok/live/rooms/search/): $0.0025 per call · about 20 results per page
- [TikTok photo post search](https://okdata.online/apis/tiktok/image_posts/search/): $0.0025 per call · about 20 posts per page
- [TikTok similar accounts](https://okdata.online/apis/tiktok/users/related/): $0.0025 per call · about 30 accounts per page
- [TikTok search suggestions](https://okdata.online/apis/tiktok/suggestions/list/): $0.0025 per call · about 10 board entries per page
- [TikTok Shop creator](https://okdata.online/apis/tiktok/shop/creators/get/): $0.0025 per call
- [TikTok Explore videos](https://okdata.online/apis/tiktok/explore/videos/list/): $0.0025 per call · about 16 videos per page
- [TikTok account LIVE status](https://okdata.online/apis/tiktok/live/users/get/): $0.0025 per call
- [TikTok LIVE shopping bag](https://okdata.online/apis/tiktok/live/rooms/products/list/): $0.0025 per call · about 15 products per page
- [TikTok LIVE shopping ranking](https://okdata.online/apis/tiktok/live/streamers/trending/): $0.0025 per call · about 99 results per page
- [TikTok Shop hot sellers](https://okdata.online/apis/tiktok/shop/products/trending/): $0.0025 per call · about 20 products per page
- [TikTok Shop categories](https://okdata.online/apis/tiktok/shop/categories/list/): $0.0025 per call · about 300 results per page
- [TikTok Shop category products](https://okdata.online/apis/tiktok/shop/categories/products/list/): $0.0025 per call · about 15 products per page
- [TikTok video speech to text](https://okdata.online/apis/tiktok/videos/asr/get/): $0.06 per call
- [TikTok video files](https://okdata.online/apis/tiktok/videos/media/get/): $0.0025 per call
- [TikTok trending hashtags](https://okdata.online/apis/tiktok/trends/hashtags/list/): $0.0025 per call · about 50 board entries per page
- [TikTok trending hashtags, past days](https://okdata.online/apis/tiktok/trends/hashtags/history/): $0.0025 per call · about 150 board entries per page
- [TikTok music chart](https://okdata.online/apis/tiktok/trends/music/list/): $0.0025 per call · about 10 results per page
- [TikTok hashtag search](https://okdata.online/apis/tiktok/hashtags/search/): $0.0025 per call · about 20 results per page
- [TikTok music search](https://okdata.online/apis/tiktok/music/search/): $0.0025 per call · about 30 results per page
- [TikTok music detail](https://okdata.online/apis/tiktok/music/get/): $0.0025 per call
- [TikTok videos using a sound](https://okdata.online/apis/tiktok/music/videos/list/): $0.0025 per call · about 15 videos per page
- [TikTok trending searches](https://okdata.online/apis/tiktok/trends/keywords/list/): $0.0025 per call · about 100 board entries per page
- [TikTok Ads Library ad detail](https://okdata.online/apis/tiktok/ads/get/): $0.005 per call
- [TikTok trending feed](https://okdata.online/apis/tiktok/videos/trending/): $0.005 per call · about 15 videos per page
- [TikTok video stats by day](https://okdata.online/apis/tiktok/videos/metrics/): $0.0025 per call
- [TikTok fake view check](https://okdata.online/apis/tiktok/videos/fake_views/get/): $0.022 per call
- [TikTok account milestones](https://okdata.online/apis/tiktok/users/milestones/get/): $0.0025 per call
- [TikTok place search](https://okdata.online/apis/tiktok/places/search/): $0.0025 per call · about 20 results per page
- [TikTok trending hashtag figures](https://okdata.online/apis/tiktok/trends/hashtags/metrics/): $0.0025 per call
- [TikTok LIVE rooms by category](https://okdata.online/apis/tiktok/live/rooms/recommended/): $0.0025 per call · about 12 results per page
- [TikTok Shop search suggestions](https://okdata.online/apis/tiktok/shop/suggestions/list/): $0.0025 per call · about 20 board entries per page
- [TikTok top ad second by second](https://okdata.online/apis/tiktok/creative_center/ads/metrics/): $0.0025 per call
- [TikTok video comment keywords](https://okdata.online/apis/tiktok/videos/comment_keywords/list/): $0.0025 per call · about 20 board entries per page
- [TikTok account followers by country](https://okdata.online/apis/tiktok/users/audience/get/): $0.12 per call
