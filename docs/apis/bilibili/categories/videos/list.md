# Bilibili videos in a sub-section API

> The videos published in one Bilibili sub-section over a range of days, 50 a page: the last 7 days unless since or until says otherwise, most viewed first or by newest, saves, danmaku or comments. Each has title, description, the uploader, length, views, comments, danmaku and saves; ext has its place in the list and how many videos the sub-section has in all. Likes are not included. A short page is not the end.

Canonical page: https://okdata.online/apis/bilibili/categories/videos/list/

- **Endpoint**: `GET /v1/bilibili/list/category_videos`
- **ID**: `bilibili.list.category_videos`
- **Price**: $0.028 per call · about 50 videos per page
- **Returns**: a page of about 50 videos (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Content research, Trend research

## Price

One call costs $0.028 and returns one page of about 50 videos. Collecting 1,000 videos takes about 20 calls, $0.56 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `category` | string | yes |  | The sub-section number, such as 17 single-player games, 172 mobile games, 21 daily life, 138 comedy, 201 science, 207 finance and business, 95 digital gadgets, 231 computing, 27 animation, 31 song covers, 193 music videos, 76 cooking, 157 beauty, 158 outfits, 164 fitness, 249 soccer, 235 basketball, 176 cars, 218 cats, 182 film talk or 254 parenting. Top-level sections are not accepted. (e.g. `17`) |
| `sort` | string: most_viewed / newest / most_favorited / most_danmaku / most_commented | no | `most_viewed` | most_viewed (the default), newest, most_favorited, most_danmaku or most_commented. |
| `since` | string | no |  | First publish date, YYYY-MM-DD (Beijing time), inclusive; with since alone the range runs to today. since and until may be at most 90 days apart. (e.g. `2026-12-18`) |
| `until` | string | no |  | Last publish date, YYYY-MM-DD (Beijing time), inclusive; with until alone the range starts 6 days earlier. (e.g. `2026-12-24`) |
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
curl -G "https://api.okdata.online/v1/bilibili/list/category_videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'category=17'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/bilibili/list/category_videos",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"category": "17"},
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
const url = new URL('https://api.okdata.online/v1/bilibili/list/category_videos');
url.searchParams.set('category', "17");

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
    "capability": "bilibili.list.category_videos",
    "category": "17"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Bilibili videos in a sub-section and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "BV1Gx4y1H7kQ",
        "url": "https://www.bilibili.com/video/BV1Gx4y1H7kQ",
        "type": "video",
        "title": "用 Claude Code 半小时做完一个爬虫面板",
        "text": "从零开始，全程不写一行 CSS。",
        "lang": "zh",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "3546581234567890",
          "username": null,
          "name": "周末写代码",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 88100,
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
          "编程",
          "AI"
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
    "capability": "bilibili.list.category_videos",
    "result_status": "complete",
    "billing": {
      "amount": "0.028",
      "currency": "USD",
      "balance_after": "9.972"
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

### How much does the Bilibili videos in a sub-section API cost?

One call costs $0.028 and returns one page of about 50 videos. Collecting 1,000 videos takes about 20 calls, $0.56 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.028.

### Do I need a Bilibili account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Bilibili; nothing is fetched with your own Bilibili account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Bilibili does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Bilibili endpoints

- [Bilibili video search](https://okdata.online/apis/bilibili/videos/search/): $0.0025 per call · about 20 videos per page
- [Bilibili video detail](https://okdata.online/apis/bilibili/videos/get/): $0.0025 per call
- [Bilibili video comments](https://okdata.online/apis/bilibili/videos/comments/list/): $0.0025 per call · about 20 comments per page
- [Bilibili dynamic detail](https://okdata.online/apis/bilibili/dynamics/get/): $0.0025 per call
- [Bilibili dynamic comments](https://okdata.online/apis/bilibili/dynamics/comments/list/): $0.0035 per call · about 20 comments per page
- [Bilibili hot searches](https://okdata.online/apis/bilibili/trends/list/): $0.0025 per call · about 50 board entries per page
- [Bilibili account profile](https://okdata.online/apis/bilibili/users/get/): $0.0025 per call
- [Bilibili account videos](https://okdata.online/apis/bilibili/users/videos/list/): $0.0025 per call · about 30 videos per page
- [Bilibili comment replies](https://okdata.online/apis/bilibili/comments/replies/list/): $0.0025 per call · about 20 comments per page
- [Bilibili popular videos](https://okdata.online/apis/bilibili/videos/trending/): $0.0025 per call · about 20 videos per page
- [Bilibili Huahuo creator search](https://okdata.online/apis/bilibili/huahuo/creators/search/): $0.028 per call · about 20 creators per page
- [Bilibili Huahuo creator profile](https://okdata.online/apis/bilibili/huahuo/creators/get/): $0.016 per call
- [Bilibili Huahuo follower history](https://okdata.online/apis/bilibili/huahuo/creators/followers/history/): $0.016 per call
- [Bilibili Huahuo similar creators](https://okdata.online/apis/bilibili/huahuo/creators/similar/): $0.016 per call · about 20 creators per page
- [Bilibili Huahuo creator rankings](https://okdata.online/apis/bilibili/huahuo/creators/rankings/): $0.016 per call · about 50 creators per page
- [Bilibili live room](https://okdata.online/apis/bilibili/live/rooms/get/): $0.0025 per call
- [Bilibili account live status](https://okdata.online/apis/bilibili/live/users/get/): $0.0025 per call
- [Bilibili danmaku](https://okdata.online/apis/bilibili/videos/danmaku/list/): $0.075 per call
- [Bilibili video subtitles](https://okdata.online/apis/bilibili/videos/transcript/get/): $0.005 per call
- [Bilibili video speech to text](https://okdata.online/apis/bilibili/videos/asr/get/): $0.06 per call
- [Bilibili account search](https://okdata.online/apis/bilibili/users/search/): $0.0025 per call · about 20 accounts per page
- [Bilibili video and audio tracks](https://okdata.online/apis/bilibili/videos/media/get/): $0.005 per call
- [Bilibili related videos](https://okdata.online/apis/bilibili/videos/related/list/): $0.06 per call · about 40 posts per page
- [Bilibili weekly must-watch](https://okdata.online/apis/bilibili/videos/weekly/list/): $0.06 per call · about 50 posts per page
- [Bilibili must-see classics](https://okdata.online/apis/bilibili/videos/classics/list/): $0.06 per call · about 100 posts per page
- [Bilibili account collections](https://okdata.online/apis/bilibili/users/collections/list/): $0.06 per call · about 20 results per page
- [Bilibili collection videos](https://okdata.online/apis/bilibili/collections/videos/list/): $0.06 per call · about 30 videos per page
- [Bilibili dynamic comment replies](https://okdata.online/apis/bilibili/dynamics/comments/replies/list/): $0.035 per call · about 20 comments per page
- [Bilibili anime or series](https://okdata.online/apis/bilibili/bangumi/get/): $0.0025 per call
- [Bilibili episode comments](https://okdata.online/apis/bilibili/bangumi/comments/list/): $0.0025 per call · about 20 comments per page
- [Bilibili account dynamics](https://okdata.online/apis/bilibili/users/dynamics/list/): $0.0025 per call · about 12 posts per page
- [Bilibili game page](https://okdata.online/apis/bilibili/games/get/): $0.0025 per call
- [Bilibili game rating](https://okdata.online/apis/bilibili/games/review_summary/get/): $0.0025 per call
- [Bilibili game reviews](https://okdata.online/apis/bilibili/games/reviews/list/): $0.0025 per call · about 10 reviews per page
- [Bilibili game review replies](https://okdata.online/apis/bilibili/games/reviews/replies/list/): $0.0025 per call · about 10 comments per page
- [Bilibili game search](https://okdata.online/apis/bilibili/games/search/): $0.0025 per call · about 20 products per page
- [Bilibili game boards](https://okdata.online/apis/bilibili/games/trending/): $0.0025 per call · about 20 products per page
- [Bilibili Huahuo product board](https://okdata.online/apis/bilibili/huahuo/products/trending/): $0.016 per call · about 90 products per page
- [Bilibili Huahuo video board](https://okdata.online/apis/bilibili/huahuo/videos/trending/): $0.016 per call · about 15 videos per page
- [Bilibili game test schedule](https://okdata.online/apis/bilibili/games/tests/list/): $0.0025 per call · about 20 products per page
- [Bilibili related games](https://okdata.online/apis/bilibili/games/related/list/): $0.0025 per call · about 10 products per page
- [Bilibili game guide search](https://okdata.online/apis/bilibili/games/guides/search/): $0.0025 per call · about 20 posts per page
- [Bilibili home feed](https://okdata.online/apis/bilibili/home/videos/list/): $0.0025 per call · about 8 videos per page
- [Bilibili Huahuo seeding creator board](https://okdata.online/apis/bilibili/huahuo/creators/seeding/trending/): $0.016 per call · about 50 creators per page
- [Bilibili Huahuo commerce creator board](https://okdata.online/apis/bilibili/huahuo/creators/commerce/trending/): $0.016 per call · about 50 creators per page
- [Bilibili Huahuo creators selling a product](https://okdata.online/apis/bilibili/huahuo/products/creators/list/): $0.016 per call · about 50 creators per page
- [Bilibili Huahuo creator's recent videos](https://okdata.online/apis/bilibili/huahuo/creators/videos/list/): $0.016 per call · about 10 videos per page
- [Bilibili Huahuo creator video figures](https://okdata.online/apis/bilibili/huahuo/creators/metrics/get/): $0.016 per call
- [Bilibili Huahuo creator hit rates](https://okdata.online/apis/bilibili/huahuo/creators/highlights/get/): $0.016 per call
- [Bilibili anime reviews](https://okdata.online/apis/bilibili/bangumi/reviews/list/): $0.005 per call · about 6 reviews per page
- [Bilibili anime schedule](https://okdata.online/apis/bilibili/bangumi/schedule/list/): $0.095 per call · about 50 results per page
- [Bilibili Manga charts](https://okdata.online/apis/bilibili/manga/trending/): $0.095 per call · about 50 results per page
- [Bilibili topic posts](https://okdata.online/apis/bilibili/topics/posts/list/): $0.06 per call · about 20 posts per page
- [Bilibili rankings](https://okdata.online/apis/bilibili/videos/ranking/list/): $0.016 per call · about 100 posts per page
- [Bilibili live rooms now](https://okdata.online/apis/bilibili/live/rooms/list/): $0.028 per call · about 30 results per page
- [Bilibili topic search](https://okdata.online/apis/bilibili/topics/search/): $0.06 per call · about 20 results per page
- [Bilibili topic](https://okdata.online/apis/bilibili/topics/get/): $0.0025 per call
- [Bilibili search suggestions](https://okdata.online/apis/bilibili/keywords/related/): $0.0025 per call · about 10 results per page
- [Bilibili's ticketed events](https://okdata.online/apis/bilibili/events/list/): $0.028 per call · about 16 results per page
- [Bilibili event and its tickets](https://okdata.online/apis/bilibili/events/get/): $0.0025 per call
- [Bilibili season episodes](https://okdata.online/apis/bilibili/bangumi/episodes/list/): $0.028 per call · about 20 posts per page
- [Bilibili anime and film library](https://okdata.online/apis/bilibili/bangumi/library/list/): $0.045 per call · about 20 results per page
- [Bilibili anime and film charts](https://okdata.online/apis/bilibili/bangumi/ranking/list/): $0.095 per call · about 100 results per page
- [Bilibili anime reviews, all of them](https://okdata.online/apis/bilibili/bangumi/reviews/all/list/): $0.022 per call · about 20 reviews per page
