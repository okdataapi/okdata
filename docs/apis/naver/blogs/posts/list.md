# A Naver blog's posts API

> The latest posts of one Naver blog, 20 a page: title, excerpt, link, category, likes, comments, shares, images and publish time.

Canonical page: https://okdata.online/apis/naver/blogs/posts/list/

- **Endpoint**: `GET /v1/naver/list/blog_posts`
- **ID**: `naver.list.blog_posts`
- **Price**: $0.095 per call · about 20 posts per page
- **Returns**: a page of about 20 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Content research, Creator discovery

## Price

One call costs $0.095 and returns one page of about 20 posts. Collecting 1,000 posts takes about 50 calls, $4.75 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `username` | string | yes |  | The blog's ID, as in blog.naver.com/<id>. (e.g. `naverofficial`) |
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
curl -G "https://api.okdata.online/v1/naver/list/blog_posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'username=naverofficial'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/naver/list/blog_posts",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"username": "naverofficial"},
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
const url = new URL('https://api.okdata.online/v1/naver/list/blog_posts');
url.searchParams.set('username', "naverofficial");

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
    "capability": "naver.list.blog_posts",
    "username": "naverofficial"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use A Naver blog's posts and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "trailkit/224467133507",
        "url": "https://blog.naver.com/trailkit/224467133507",
        "type": "article",
        "title": "백패킹 장비 정리",
        "text": "1박 2일 백패킹에 챙긴 장비와 무게를 정리했어요.",
        "lang": "ko",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "trailkit",
          "username": "trailkit",
          "name": "트레일킷",
          "avatar_url": null,
          "followers": null,
          "verified": null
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
        "hashtags": [
          "백패킹"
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
    "capability": "naver.list.blog_posts",
    "result_status": "complete",
    "billing": {
      "amount": "0.095",
      "currency": "USD",
      "balance_after": "9.905"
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

### How much does the A Naver blog's posts API cost?

One call costs $0.095 and returns one page of about 20 posts. Collecting 1,000 posts takes about 50 calls, $4.75 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.095.

### Do I need a Naver account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Naver; nothing is fetched with your own Naver account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Naver does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Naver endpoints

- [Naver blog search](https://okdata.online/apis/naver/posts/search/): $0.0035 per call · about 10 posts per page
- [Naver blog post details](https://okdata.online/apis/naver/posts/get/): $0.0035 per call
- [Naver blog post comments](https://okdata.online/apis/naver/posts/comments/list/): $0.06 per call · about 20 comments per page
- [Naver News by section](https://okdata.online/apis/naver/news/section/list/): $0.022 per call · about 30 results per page
- [Naver News comments](https://okdata.online/apis/naver/news/comments/list/): $0.0025 per call · about 50 comments per page
- [Naver News most read](https://okdata.online/apis/naver/news/trending/): $0.045 per call · about 50 results per page
- [Naver Knowledge iN search](https://okdata.online/apis/naver/questions/search/): $0.009 per call · about 10 posts per page
- [Naver search suggestions](https://okdata.online/apis/naver/suggestions/list/): $0.0035 per call · about 10 board entries per page
- [Naver place reviews](https://okdata.online/apis/naver/places/reviews/list/): $0.0035 per call · about 50 reviews per page
