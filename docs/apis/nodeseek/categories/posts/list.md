# NodeSeek category posts API

> One NodeSeek category's posts in the forum's order (pinned ones first, then the most recently active), about 100 a page: title, the poster's name, position (ext.rank), category (ext.category) and link. No text or time; a post's text is in nodeseek.get.post.

Canonical page: https://okdata.online/apis/nodeseek/categories/posts/list/

- **Endpoint**: `GET /v1/nodeseek/list/category_posts`
- **ID**: `nodeseek.list.category_posts`
- **Price**: $0.0025 per call · about 100 posts per page
- **Returns**: a page of about 100 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Trend research

## Price

One call costs $0.0025 and returns one page of about 100 posts. Collecting 1,000 posts takes about 10 calls, $0.025 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `category` | string | yes |  | The category name as in its link, such as daily, tech, info, review or trade. (e.g. `tech`) |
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
curl -G "https://api.okdata.online/v1/nodeseek/list/category_posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'category=tech'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/nodeseek/list/category_posts",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"category": "tech"},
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
const url = new URL('https://api.okdata.online/v1/nodeseek/list/category_posts');
url.searchParams.set('category', "tech");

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
    "capability": "nodeseek.list.category_posts",
    "category": "tech"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use NodeSeek category posts and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1033",
        "url": "https://www.nodeseek.com/post-1033-1",
        "type": "text",
        "title": "[小白入门科普] 服务器行业黑话大全 持续更新中",
        "text": "# 玉米\n### 域名\n# 小鸡\n### vps，虚拟服务器，指由独立服务器虚拟出来的小型服务器。",
        "lang": "zh",
        "published_at": "2023-01-26T14:10:00Z",
        "author": {
          "id": "trailkit",
          "username": "trailkit",
          "name": null,
          "avatar_url": null,
          "followers": null,
          "verified": null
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
    "capability": "nodeseek.list.category_posts",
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

### How much does the NodeSeek category posts API cost?

One call costs $0.0025 and returns one page of about 100 posts. Collecting 1,000 posts takes about 10 calls, $0.025 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a NodeSeek account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from NodeSeek; nothing is fetched with your own NodeSeek account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if NodeSeek does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More NodeSeek endpoints

- [NodeSeek latest posts](https://okdata.online/apis/nodeseek/posts/list/): $0.0025 per call · about 20 posts per page
- [NodeSeek post](https://okdata.online/apis/nodeseek/posts/get/): $0.0025 per call
- [NodeSeek post replies](https://okdata.online/apis/nodeseek/posts/comments/list/): $0.0025 per call · about 10 comments per page
