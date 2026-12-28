# Weibo post search by date API

> Posts matching keywords that were posted between two days (Beijing time), newest first, about 10 a page: text, author, the post it reposts, pictures and time to the minute. Use it to look back past what the live search shows.

Canonical page: https://okdata.online/apis/weibo/posts/timerange/search/

- **Endpoint**: `GET /v1/weibo/search/post_timerange`
- **ID**: `weibo.search.post_timerange`
- **Price**: $0.0025 per call · about 10 posts per page
- **Returns**: a page of about 10 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Word of mouth, Trend research

## Price

One call costs $0.0025 and returns one page of about 10 posts. Collecting 1,000 posts takes about 100 calls, $0.25 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `新能源`) |
| `since` | string | yes |  | First day, YYYY-MM-DD, Beijing time. (e.g. `2026-11-28`) |
| `until` | string | yes |  | Last day, YYYY-MM-DD, Beijing time (that day included). (e.g. `2026-11-29`) |
| `only` | string: original / verified | no |  | Only original posts (no reposts), or only posts by verified accounts. |
| `media` | string: image / video | no |  | Only posts with pictures, or only posts with a video. |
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
curl -G "https://api.okdata.online/v1/weibo/search/post_timerange" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=新能源' \
  --data-urlencode 'since=2026-11-28' \
  --data-urlencode 'until=2026-11-29'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/weibo/search/post_timerange",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "新能源", "since": "2026-11-28", "until": "2026-11-29"},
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
const url = new URL('https://api.okdata.online/v1/weibo/search/post_timerange');
url.searchParams.set('query', "新能源");
url.searchParams.set('since', "2026-11-28");
url.searchParams.set('until', "2026-11-29");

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
    "capability": "weibo.search.post_timerange",
    "query": "新能源",
    "since": "2026-11-28",
    "until": "2026-11-29"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Weibo post search by date and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "5098765432109876",
        "url": "https://weibo.com/1234567890/PbQ7rT2xZ",
        "type": "text",
        "title": null,
        "text": "新品今天开售，评论区抽三位送同款。",
        "lang": "zh",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "1234567890",
          "username": null,
          "name": "轻装户外官方",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 532000,
          "verified": true
        },
        "metrics": {
          "views": null,
          "likes": 48200,
          "comments": 1312,
          "shares": null,
          "favorites": null,
          "reposts": 640
        },
        "images": [
          "https://wx1.sinaimg.example.com/large/abc123.jpg"
        ],
        "hashtags": [
          "新品发布"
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
    "capability": "weibo.search.post_timerange",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
    },
    "unavailable": {
      "metrics.views": "platform",
      "metrics.shares": "platform",
      "metrics.favorites": "platform"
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

### How much does the Weibo post search by date API cost?

One call costs $0.0025 and returns one page of about 10 posts. Collecting 1,000 posts takes about 100 calls, $0.25 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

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
- [Weibo live room](https://okdata.online/apis/weibo/live/rooms/get/): $0.035 per call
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
