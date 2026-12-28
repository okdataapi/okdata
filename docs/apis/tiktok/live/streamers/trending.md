# TikTok LIVE shopping ranking API

> TikTok's LIVE shopping ranking in the US for the current period: the top 99 live sellers with rank, handle, name, followers, TikTok's points and the room they are live in now, and when the period ends.

Canonical page: https://okdata.online/apis/tiktok/live/streamers/trending/

- **Endpoint**: `GET /v1/tiktok/live/streamers/trending`
- **ID**: `tiktok.live.streamers.trending`
- **Price**: $0.0025 per call · about 99 results per page
- **Returns**: a page of about 99 results (`data.items`, LiveStreamer objects)
- **Status**: preview
- **Good for**: Creator discovery, Trend research

## Price

One call costs $0.0025 and returns one page of about 99 results. Collecting 1,000 results takes about 11 calls, $0.0275 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [LiveStreamer](https://okdata.online/docs/objects/live_streamer/).

| Field | Type | Description |
|---|---|---|
| `id` | string | The streamer's ID on the board's source: the Xingtu creator ID on Douyin (what douyin.xingtu.creators.get takes), the user ID on TikTok. |
| `url` | string \| null | The streamer's page, where there is one. |
| `username` | string \| null | Handle, where the board gives one. |
| `name` | string \| null | Display name; null where the platform gives none. |
| `avatar_url` | string \| null | Avatar image URL. |
| `followers` | integer \| null | Followers. |
| `rank` | integer \| null | Place on the board, from 1; null outside boards. |
| `score` | number \| null | The board's score: TikTok's points, or Xingtu's score from 0 to 1. |
| `category` | string \| null | Content or product category, in the platform's words. |
| `room_id` | string \| null | The room the streamer is live in now, where the board gives it. |
| `days` | integer \| null | Days the figures cover; null when the board does not say. |
| `sessions` | integer \| null | Live sessions in the period. |
| `avg_views` | integer \| null | Average views a session. |
| `avg_unique_viewers` | integer \| null | Average people who watched a session. |
| `avg_viewers` | integer \| null | Average people watching at once. |
| `peak_viewers` | integer \| null | Most people watching at once. |
| `avg_watch_seconds` | integer \| null | Average seconds a viewer stayed. |
| `new_followers` | integer \| null | Followers gained live in the period. |
| `engagement_rate` | Band \| null | Engagement rate as the platform works it out, 0 to 1, as a band. |
| `gmv` | Band \| null | Sales over the period, in yuan, as a band. |
| `avg_gmv` | Band \| null | Average sales a session, in yuan, as a band. |
| `gpm` | Band \| null | Sales per thousand views (GPM), in yuan, as a band. |
| `avg_price` | Band \| null | Average price of the products sold, in yuan, as a band. |
| `products` | integer \| null | Products sold live in the period. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/tiktok/live/streamers/trending" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/tiktok/live/streamers/trending",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["rank"], row["name"], row["followers"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/tiktok/live/streamers/trending');

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.rank, row.name, row.followers);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "tiktok.live.streamers.trending"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use TikTok LIVE shopping ranking and list the top ten streamers with their followers and figures.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "6812345678901234567",
        "url": "https://www.tiktok.com/@trailkit",
        "username": "trailkit",
        "name": "Trail Kit",
        "avatar_url": "https://cdn.example.com/avatar/1.jpg",
        "followers": 332892,
        "rank": 1,
        "score": 3934824065,
        "category": null,
        "room_id": "7709659016938523422",
        "days": null,
        "sessions": null,
        "avg_views": null,
        "avg_unique_viewers": null,
        "avg_viewers": null,
        "peak_viewers": null,
        "avg_watch_seconds": null,
        "new_followers": null,
        "engagement_rate": null,
        "gmv": null,
        "avg_gmv": null,
        "gpm": null,
        "avg_price": null,
        "products": null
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
    "capability": "tiktok.live.streamers.trending",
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

### How much does the TikTok LIVE shopping ranking API cost?

One call costs $0.0025 and returns one page of about 99 results. Collecting 1,000 results takes about 11 calls, $0.0275 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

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
- [TikTok top videos board (US)](https://okdata.online/apis/tiktok/creative_center/videos/trending/): $0.0025 per call · about 50 videos per page
- [TikTok trending hashtag figures](https://okdata.online/apis/tiktok/trends/hashtags/metrics/): $0.0025 per call
- [TikTok LIVE rooms by category](https://okdata.online/apis/tiktok/live/rooms/recommended/): $0.0025 per call · about 12 results per page
- [TikTok Shop search suggestions](https://okdata.online/apis/tiktok/shop/suggestions/list/): $0.0025 per call · about 20 board entries per page
- [TikTok top ad second by second](https://okdata.online/apis/tiktok/creative_center/ads/metrics/): $0.0025 per call
- [TikTok video comment keywords](https://okdata.online/apis/tiktok/videos/comment_keywords/list/): $0.0025 per call · about 20 board entries per page
- [TikTok account followers by country](https://okdata.online/apis/tiktok/users/audience/get/): $0.12 per call
