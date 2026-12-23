# Zhihu comment replies API

> The replies under a top-level comment on a Zhihu answer, article or question, by the comment's ID and where it is (post_id), 20 a page: text, time, replier, likes and IP location; post_id is the answer, article or question, parent_id the comment.

Canonical page: https://okdata.online/apis/zhihu/comments/replies/list/

- **Endpoint**: `GET /v1/zhihu/list/comment_replies`
- **ID**: `zhihu.list.comment_replies`
- **Price**: $0.0025 per call · about 20 comments per page
- **Returns**: a page of about 20 comments (`data.items`, Comment objects)
- **Status**: preview
- **Good for**: Word of mouth

## Price

One call costs $0.0025 and returns one page of about 20 comments. Collecting 1,000 comments takes about 50 calls, $0.125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The top-level comment ID (digits), from zhihu.list.answer_comments, zhihu.list.article_comments or zhihu.list.question_comments. (e.g. `10170561243`) |
| `post_id` | string | yes |  | Where the comment is: the link of the answer (zhihu.com/question/…/answer/…), article (zhuanlan.zhihu.com/p/…) or question (zhihu.com/question/…), or the answer ID. (e.g. `https://www.zhihu.com/answer/2509154330`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Comment](https://okdata.online/docs/objects/comment/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Comment ID. |
| `post_id` | string | ID of the post it is under. |
| `parent_id` | string \| null | The comment it replies to; null for top-level comments. |
| `text` | string | Comment text. |
| `published_at` | string | When it was posted, ISO 8601 in UTC. |
| `author` | AccountRef | Who wrote it. |
| `likes` | integer \| null | Likes on the comment. |
| `replies` | integer \| null | Replies under it. |
| `ip_location` | string \| null | Region label the platform shows next to the comment, if any. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/zhihu/list/comment_replies" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=10170561243' \
  --data-urlencode 'post_id=https://www.zhihu.com/answer/2509154330'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zhihu/list/comment_replies",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "10170561243", "post_id": "https://www.zhihu.com/answer/2509154330"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["likes"], row["text"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/zhihu/list/comment_replies');
url.searchParams.set('id', "10170561243");
url.searchParams.set('post_id', "https://www.zhihu.com/answer/2509154330");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.likes, row.text);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "zhihu.list.comment_replies",
    "id": "10170561243",
    "post_id": "https://www.zhihu.com/answer/2509154330"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Zhihu comment replies, read the first two pages and sum up what people praise and complain about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7302000000000000001",
        "post_id": "7301234567890123456",
        "parent_id": null,
        "text": "这个帐篷收起来好小，求链接",
        "published_at": "2026-11-02T11:04:00Z",
        "author": {
          "id": "b32409944256dfd62a963434fcda6aa9",
          "username": "qingzhuang-tubu",
          "name": "轻装徒步",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 15700,
          "verified": true
        },
        "likes": 214,
        "replies": 9,
        "ip_location": "浙江"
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
    "capability": "zhihu.list.comment_replies",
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

### How much does the Zhihu comment replies API cost?

One call costs $0.0025 and returns one page of about 20 comments. Collecting 1,000 comments takes about 50 calls, $0.125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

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
- [Zhihu collection items](https://okdata.online/apis/zhihu/collections/items/list/): $0.06 per call · about 20 posts per page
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
