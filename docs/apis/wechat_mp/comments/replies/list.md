# Official Account comment replies API

> The replies under one comment on an article, by the comment's ID and the article's link: text, replier, likes, time posted and IP location. The first batch only, without further pages.

Canonical page: https://okdata.online/apis/wechat_mp/comments/replies/list/

- **Endpoint**: `GET /v1/wechat_mp/list/comment_replies`
- **ID**: `wechat_mp.list.comment_replies`
- **Price**: $0.035 per call · about 3 comments per page
- **Returns**: a page of about 3 comments (`data.items`, Comment objects)
- **Status**: preview
- **Good for**: Word of mouth

## Price

One call costs $0.035 and returns one page of about 3 comments. Collecting 1,000 comments takes about 334 calls, $11.69 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The comment ID (digits): the id wechat_mp.articles.comments.list gives. (e.g. `4898789068743115328`) |
| `post_id` | string | yes |  | The link of the article the comment is on (an article is named by its link): the long link with __biz, mid, idx and sn, or the short /s/ link. (e.g. `https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667039128&idx=1&sn=d0caf3b8df75fe7376f7c379eda6128f`) |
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
curl -G "https://api.okdata.online/v1/wechat_mp/list/comment_replies" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=4898789068743115328' \
  --data-urlencode 'post_id=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667039128&idx=1&sn=d0caf3b8df75fe7376f7c379eda6128f'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/wechat_mp/list/comment_replies",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "4898789068743115328", "post_id": "https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667039128&idx=1&sn=d0caf3b8df75fe7376f7c379eda6128f"},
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
const url = new URL('https://api.okdata.online/v1/wechat_mp/list/comment_replies');
url.searchParams.set('id', "4898789068743115328");
url.searchParams.set('post_id', "https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667039128&idx=1&sn=d0caf3b8df75fe7376f7c379eda6128f");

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
    "capability": "wechat_mp.list.comment_replies",
    "id": "4898789068743115328",
    "post_id": "https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667039128&idx=1&sn=d0caf3b8df75fe7376f7c379eda6128f"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Official Account comment replies, read the first two pages and sum up what people praise and complain about.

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
          "id": "MzA5NTI3MjIwMA==",
          "username": "chuhai_growth",
          "name": "出海增长笔记",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": null,
          "verified": true
        },
        "likes": 214,
        "replies": 9,
        "ip_location": "浙江"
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
    "capability": "wechat_mp.list.comment_replies",
    "result_status": "complete",
    "billing": {
      "amount": "0.035",
      "currency": "USD",
      "balance_after": "9.965"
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

### How much does the Official Account comment replies API cost?

One call costs $0.035 and returns one page of about 3 comments. Collecting 1,000 comments takes about 334 calls, $11.69 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.035.

### Do I need a WeChat Official Accounts account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from WeChat Official Accounts; nothing is fetched with your own WeChat Official Accounts account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if WeChat Official Accounts does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More WeChat Official Accounts endpoints

- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/): $0.064 per account · at most $0.64 per call
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/): $0.022 per call · about 10 articles per page
- [Official Account article detail](https://okdata.online/apis/wechat_mp/articles/get/): $0.022 per call
- [Official Account profile](https://okdata.online/apis/wechat_mp/accounts/get/): $0.022 per call
- [Official Account article comments](https://okdata.online/apis/wechat_mp/articles/comments/list/): $0.035 per call · about 20 comments per page
- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/): $0.035 per call
- [Official Account owner](https://okdata.online/apis/wechat_mp/accounts/owner/get/): $0.19 per call
- [Huxuan Official Account search](https://okdata.online/apis/wechat_mp/huxuan/creators/search/): $0.19 per call · about 30 creators per page
- [Huxuan Official Account profile](https://okdata.online/apis/wechat_mp/huxuan/creators/get/): $0.095 per call
- [Huxuan Official Account articles](https://okdata.online/apis/wechat_mp/huxuan/creators/articles/list/): $0.19 per call · about 20 articles per page
- [Huxuan Official Account article](https://okdata.online/apis/wechat_mp/huxuan/articles/get/): $0.095 per call
- [Official Account article with stats](https://okdata.online/apis/wechat_mp/articles/full/get/): $0.075 per call
- [WeChat popular articles](https://okdata.online/apis/wechat_mp/articles/trending/): $0.075 per call · about 50 articles per page
- [WeChat Official Account: its Channels account](https://okdata.online/apis/wechat_mp/accounts/channel/get/): $0.38 per call
- [WeChat breakout articles from small accounts](https://okdata.online/apis/wechat_mp/articles/breakouts/list/): $0.075 per call · about 50 posts per page
- [WeChat 100k+ and original hit articles](https://okdata.online/apis/wechat_mp/articles/top/list/): $0.012 per call · about 50 posts per page
- [WeChat accounts by headline read growth](https://okdata.online/apis/wechat_mp/accounts/trending/): $0.012 per call · about 20 accounts per page
- [Official Account article archive search](https://okdata.online/apis/wechat_mp/articles/search/): $0.009 per call · about 20 articles per page
