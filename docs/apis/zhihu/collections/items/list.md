# Zhihu collection items API

> What one public Zhihu collection holds, 20 a page in the collection's order: answers and articles (an answer has its question as title), pins and videos, each with its text or opening, author, upvotes, comments and posting time; ext has the kind, thanks and when it was added. Answers often come with their opening only: zhihu.get.answer has the full text.

Canonical page: https://okdata.online/apis/zhihu/collections/items/list/

- **Endpoint**: `GET /v1/zhihu/list/collection_items`
- **ID**: `zhihu.list.collection_items`
- **Price**: $0.06 per call · about 20 posts per page
- **Returns**: a page of about 20 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.06 and returns one page of about 20 posts. Collecting 1,000 posts takes about 50 calls, $3.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The collection: its number (zhihu.com/collection/<number>), its link, or the id from zhihu.list.user_collections. (e.g. `19705567`) |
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
curl -G "https://api.okdata.online/v1/zhihu/list/collection_items" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=19705567'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zhihu/list/collection_items",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "19705567"},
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
const url = new URL('https://api.okdata.online/v1/zhihu/list/collection_items');
url.searchParams.set('id', "19705567");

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
    "capability": "zhihu.list.collection_items",
    "id": "19705567"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Zhihu collection items and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "3283784039",
        "url": "https://www.zhihu.com/question/568657112/answer/3283784039",
        "type": "text",
        "title": "预算 3000 元左右，有哪些不错的露营装备推荐？",
        "text": "先说结论：帐篷和睡袋别省，其他都可以慢慢换。",
        "lang": "zh",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "b32409944256dfd62a963434fcda6aa9",
          "username": "qingzhuang-tubu",
          "name": "轻装徒步",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 15700,
          "verified": true
        },
        "metrics": {
          "views": null,
          "likes": 48200,
          "comments": 1312,
          "shares": null,
          "favorites": 9650,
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
    "capability": "zhihu.list.collection_items",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
    },
    "unavailable": {
      "metrics.views": "platform",
      "metrics.shares": "platform",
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

### How much does the Zhihu collection items API cost?

One call costs $0.06 and returns one page of about 20 posts. Collecting 1,000 posts takes about 50 calls, $3.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a Zhihu account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Zhihu; nothing is fetched with your own Zhihu account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Zhihu does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Zhihu endpoints

- [Zhihu search](https://okdata.online/apis/zhihu/posts/search/): $0.0025 per call · about 20 posts per page
- [Zhihu question answers](https://okdata.online/apis/zhihu/questions/answers/list/): $0.0025 per call · about 20 posts per page
- [Zhihu question detail](https://okdata.online/apis/zhihu/questions/get/): $0.0025 per call
- [Zhihu related questions](https://okdata.online/apis/zhihu/questions/related/list/): $0.0025 per call · about 5 posts per page
- [Zhihu answer detail](https://okdata.online/apis/zhihu/answers/get/): $0.0025 per call
- [Zhihu answer comments](https://okdata.online/apis/zhihu/answers/comments/list/): $0.0025 per call · about 10 comments per page
- [Zhihu comment replies](https://okdata.online/apis/zhihu/comments/replies/list/): $0.0025 per call · about 20 comments per page
- [Zhihu article detail](https://okdata.online/apis/zhihu/articles/get/): $0.0025 per call
- [Zhihu column articles](https://okdata.online/apis/zhihu/columns/articles/list/): $0.0025 per call · about 20 articles per page
- [Zhihu pin detail](https://okdata.online/apis/zhihu/pins/get/): $0.0025 per call
- [Zhihu hot list](https://okdata.online/apis/zhihu/trends/list/): $0.0025 per call · about 30 board entries per page
- [Zhihu user profile](https://okdata.online/apis/zhihu/users/get/): $0.0025 per call
- [Zhihu user search](https://okdata.online/apis/zhihu/users/search/): $0.0025 per call · about 20 accounts per page
- [Zhihu user answers](https://okdata.online/apis/zhihu/users/answers/list/): $0.0025 per call · about 20 posts per page
- [Zhihu user articles](https://okdata.online/apis/zhihu/users/articles/list/): $0.0025 per call · about 20 articles per page
- [Zhihu user pins](https://okdata.online/apis/zhihu/users/pins/list/): $0.0025 per call · about 20 posts per page
- [Zhihu topic search](https://okdata.online/apis/zhihu/topics/search/): $0.0025 per call · about 20 results per page
- [Zhihu search suggestions](https://okdata.online/apis/zhihu/keywords/related/): $0.022 per call · about 10 results per page
- [Zhihu user questions](https://okdata.online/apis/zhihu/users/questions/list/): $0.06 per call · about 20 posts per page
- [Zhihu user columns](https://okdata.online/apis/zhihu/users/columns/list/): $0.06 per call · about 20 results per page
- [Zhihu user collections](https://okdata.online/apis/zhihu/users/collections/list/): $0.06 per call · about 20 results per page
- [Zhihu column search](https://okdata.online/apis/zhihu/columns/search/): $0.0025 per call · about 20 results per page
- [Zhihu pin comments](https://okdata.online/apis/zhihu/pins/comments/list/): $0.0025 per call · about 20 comments per page
- [Zhihu question comments](https://okdata.online/apis/zhihu/questions/comments/list/): $0.0025 per call · about 10 comments per page
- [Zhihu article comments](https://okdata.online/apis/zhihu/articles/comments/list/): $0.0025 per call · about 20 comments per page
- [Zhihu AI answer](https://okdata.online/apis/zhihu/ai_answers/get/): $0.012 per call
- [Zhihu video search](https://okdata.online/apis/zhihu/videos/search/): $0.0025 per call · about 20 videos per page
- [Zhihu paper search](https://okdata.online/apis/zhihu/papers/search/): $0.0025 per call · about 20 posts per page
- [Zhihu e-book search](https://okdata.online/apis/zhihu/ebooks/search/): $0.0025 per call · about 20 posts per page
- [Zhihu paid story search (盐选)](https://okdata.online/apis/zhihu/paid_stories/search/): $0.0025 per call · about 20 posts per page
- [Articles Zhihu recommends next to an article](https://okdata.online/apis/zhihu/articles/related/): $0.0025 per call · about 12 articles per page
- [Zhihu search discoveries](https://okdata.online/apis/zhihu/search_discoveries/list/): $0.0025 per call · about 12 board entries per page
- [A Zhihu account's included articles](https://okdata.online/apis/zhihu/users/included_articles/list/): $0.0025 per call · about 20 posts per page
- [Zhihu home feed](https://okdata.online/apis/zhihu/home/posts/list/): $0.0025 per call · about 6 posts per page
- [Zhihu hot searches with heat](https://okdata.online/apis/zhihu/hot_searches/list/): $0.022 per call · about 30 board entries per page
