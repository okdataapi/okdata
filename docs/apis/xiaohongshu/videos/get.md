# Xiaohongshu video note with its video API

> A video note by ID or link: title, text, author, likes, comments, saves and shares, plus the video file, its length and cover, the subtitles the platform made where it has them, and whether the note is a reported brand partnership. Video notes only; an image note is the note detail’s.

Canonical page: https://okdata.online/apis/xiaohongshu/videos/get/

- **Endpoint**: `GET /v1/xiaohongshu/get/video`
- **ID**: `xiaohongshu.get.video`
- **Price**: $0.06 per call
- **Returns**: one Post object (`data.item`)
- **Status**: preview
- **Good for**: Content research, Transcripts

## Price

One call costs $0.06 and returns one post. 1,000 lookups cost $60.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The note ID (24 hex characters). Give id or url. (e.g. `6ae3fe46000000000f0275ad`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://www.xiaohongshu.com/explore/6ae3fe46000000000f0275ad`) |
| `xsec_token` | string | no |  | Optional: the note’s xsec_token, as in a note link from search results or the share sheet (…?xsec_token=…), or the ext.xsec_token of a note from note search. A url that already carries one needs nothing here. With it the note is read faster and more reliably. (e.g. `ABk3xYc0mD5aZ9T1qG8hVw2nE4pLrS6uJ0fKoI7bCyX1A=`) |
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
curl -G "https://api.okdata.online/v1/xiaohongshu/get/video" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=6ae3fe46000000000f0275ad'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/xiaohongshu/get/video",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "6ae3fe46000000000f0275ad"},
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
const url = new URL('https://api.okdata.online/v1/xiaohongshu/get/video');
url.searchParams.set('id', "6ae3fe46000000000f0275ad");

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
    "capability": "xiaohongshu.get.video",
    "id": "6ae3fe46000000000f0275ad"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Xiaohongshu video note with its video and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "6731f0a2000000001b02c3d4",
      "url": "https://www.xiaohongshu.com/explore/6731f0a2000000001b02c3d4",
      "type": "image",
      "title": "油皮夏天防晒怎么选｜实测 6 款",
      "text": "连续两周通勤实测，按清爽度和防晒力排了个序，第 3 款意外好用。",
      "lang": "zh",
      "published_at": "2026-11-02T09:30:00Z",
      "author": {
        "id": "5f1234567890abcdef123456",
        "username": null,
        "name": "通勤护肤笔记",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "followers": 46200,
        "verified": true
      },
      "metrics": {
        "views": null,
        "likes": 48200,
        "comments": 1312,
        "shares": 2210,
        "favorites": 9650,
        "reposts": null
      },
      "images": [
        "https://sns-img.example.com/6731f0a2/1.jpg",
        "https://sns-img.example.com/6731f0a2/2.jpg"
      ],
      "hashtags": [
        "防晒",
        "油皮"
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.get.video",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
    },
    "unavailable": {
      "metrics.views": "platform",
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

### How much does the Xiaohongshu video note with its video API cost?

One call costs $0.06 and returns one post. 1,000 lookups cost $60.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Xiaohongshu (RedNote) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Xiaohongshu (RedNote); nothing is fetched with your own Xiaohongshu (RedNote) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Xiaohongshu (RedNote) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Xiaohongshu (RedNote) endpoints

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/): $0.045 per call · about 20 notes per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/): $0.045 per call
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/): $0.06 per call · about 10 comments per page
- [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/): $0.022 per call
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/): $0.035 per call · about 20 notes per page
- [Xiaohongshu hot topics](https://okdata.online/apis/xiaohongshu/trends/list/): $0.035 per call · about 20 board entries per page
- [Xiaohongshu PGY creator search](https://okdata.online/apis/xiaohongshu/pgy/creators/search/): $0.045 per call · about 20 creators per page
- [Xiaohongshu PGY creator detail](https://okdata.online/apis/xiaohongshu/pgy/creators/get/): $0.045 per call
- [Xiaohongshu shop product search](https://okdata.online/apis/xiaohongshu/shop/products/search/): $0.022 per call · about 20 products per page
- [Xiaohongshu shop product reviews](https://okdata.online/apis/xiaohongshu/shop/products/reviews/list/): $0.022 per call · about 20 reviews per page
- [Xiaohongshu image search](https://okdata.online/apis/xiaohongshu/images/search/): $0.022 per call · about 20 posts per page
- [Xiaohongshu comment replies](https://okdata.online/apis/xiaohongshu/comments/replies/list/): $0.035 per call · about 5 comments per page
- [Xiaohongshu topic notes](https://okdata.online/apis/xiaohongshu/topics/notes/list/): $0.035 per call · about 10 notes per page
- [Xiaohongshu topic detail](https://okdata.online/apis/xiaohongshu/topics/get/): $0.022 per call
- [Xiaohongshu account search](https://okdata.online/apis/xiaohongshu/users/search/): $0.035 per call · about 20 accounts per page
- [Xiaohongshu shop product detail](https://okdata.online/apis/xiaohongshu/shop/products/get/): $0.022 per call
- [Xiaohongshu search suggestions](https://okdata.online/apis/xiaohongshu/keywords/related/): $0.022 per call · about 10 results per page
- [Xiaohongshu PGY keyword search index](https://okdata.online/apis/xiaohongshu/pgy/keywords/history/): $0.045 per call
- [Xiaohongshu PGY related keywords](https://okdata.online/apis/xiaohongshu/pgy/keywords/related/): $0.045 per call · about 98 results per page
- [Xiaohongshu PGY creator audience](https://okdata.online/apis/xiaohongshu/pgy/creators/audience/get/): $0.045 per call
- [Xiaohongshu PGY creator note metrics](https://okdata.online/apis/xiaohongshu/pgy/creators/metrics/): $0.045 per call
- [Xiaohongshu PGY creator notes](https://okdata.online/apis/xiaohongshu/pgy/creators/notes/list/): $0.075 per call · about 8 notes per page
- [Xiaohongshu PGY creator follower history](https://okdata.online/apis/xiaohongshu/pgy/creators/followers/history/): $0.045 per call
- [Xiaohongshu PGY similar creators](https://okdata.online/apis/xiaohongshu/pgy/creators/related/): $0.045 per call · about 4 creators per page
- [Xiaohongshu PGY trending notes](https://okdata.online/apis/xiaohongshu/pgy/notes/trending/): $0.045 per call · about 34 notes per page
- [Xiaohongshu PGY creator costs and summary](https://okdata.online/apis/xiaohongshu/pgy/creators/costs/metrics/): $0.045 per call
- [Xiaohongshu PGY creator follower quality](https://okdata.online/apis/xiaohongshu/pgy/creators/followers/metrics/): $0.045 per call
- [Xiaohongshu PGY creator core figures history](https://okdata.online/apis/xiaohongshu/pgy/creators/costs/history/): $0.045 per call
- [Xiaohongshu PGY note figures](https://okdata.online/apis/xiaohongshu/pgy/notes/get/): $0.045 per call
- [Xiaohongshu low-follower breakout notes](https://okdata.online/apis/xiaohongshu/notes/breakouts/list/): $0.016 per call · about 50 posts per page
- [RedNote video transcript](https://okdata.online/apis/xiaohongshu/videos/transcript/get/): $0.095 per call
- [RedNote image note text](https://okdata.online/apis/xiaohongshu/notes/text/get/): $0.075 per call
- [RedNote video on-screen text](https://okdata.online/apis/xiaohongshu/videos/screen_text/get/): $0.06 per call
- [RedNote image note files](https://okdata.online/apis/xiaohongshu/notes/media/get/): $0.06 per call
- [RedNote video note files](https://okdata.online/apis/xiaohongshu/videos/media/get/): $0.06 per call
- [Xiaohongshu home feed](https://okdata.online/apis/xiaohongshu/home/notes/list/): $0.022 per call · about 20 notes per page
- [Xiaohongshu PGY live sellers](https://okdata.online/apis/xiaohongshu/pgy/live_creators/search/): $0.045 per call · about 20 creators per page
- [Xiaohongshu AI answer](https://okdata.online/apis/xiaohongshu/ai_answers/get/): $0.19 per call
- [Xiaohongshu hot accounts board](https://okdata.online/apis/xiaohongshu/users/trending/): $0.022 per call · about 50 accounts per page
- [Xiaohongshu creator inspirations](https://okdata.online/apis/xiaohongshu/inspirations/list/): $0.022 per call · about 30 results per page
- [Xiaohongshu shop: related products](https://okdata.online/apis/xiaohongshu/shop/products/related/): $0.022 per call · about 20 products per page
- [Xiaohongshu shop product review summary](https://okdata.online/apis/xiaohongshu/shop/products/review_summary/get/): $0.022 per call
- [Xiaohongshu PGY note components](https://okdata.online/apis/xiaohongshu/pgy/notes/components/get/): $0.045 per call
- [Xiaohongshu hot searches](https://okdata.online/apis/xiaohongshu/hot_searches/list/): $0.012 per call · about 20 board entries per page
