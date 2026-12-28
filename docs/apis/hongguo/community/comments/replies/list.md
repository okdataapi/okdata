# Hongguo community comment replies API

> Replies under one comment in the Hongguo community, 5 to 10 a page: text, time, likes and which reply each answers (parent_id). Under a fan-made video only the first page is shown. Repliers are not named.

Canonical page: https://okdata.online/apis/hongguo/community/comments/replies/list/

- **Endpoint**: `GET /v1/hongguo/list/community_comment_replies`
- **ID**: `hongguo.list.community_comment_replies`
- **Price**: $0.035 per call · about 10 comments per page
- **Returns**: a page of about 10 comments (`data.items`, Comment objects)
- **Status**: preview
- **Good for**: Word of mouth

## Price

One call costs $0.035 and returns one page of about 10 comments. Collecting 1,000 comments takes about 100 calls, $3.50 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The comment: the id from hongguo.list.community_post_comments. (e.g. `7706904781206881049`) |
| `post_id` | string | no |  | Optional: the post or fan-made video the comment is on, as its ID or link. (e.g. `https://hongguoduanju.com/community/pugc/7696732123104824382`) |
| `type` | string: post / video | no |  | post for a post (the default) or video for a fan-made video, as on hongguo.list.community_post_comments. |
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
curl -G "https://api.okdata.online/v1/hongguo/list/community_comment_replies" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=7706904781206881049'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/hongguo/list/community_comment_replies",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "7706904781206881049"},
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
const url = new URL('https://api.okdata.online/v1/hongguo/list/community_comment_replies');
url.searchParams.set('id', "7706904781206881049");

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
    "capability": "hongguo.list.community_comment_replies",
    "id": "7706904781206881049"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Hongguo community comment replies, read the first two pages and sum up what people praise and complain about.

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
          "id": "MS4wLjABAAAAx7",
          "username": null,
          "name": "轻装徒步",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 182300,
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
    "capability": "hongguo.list.community_comment_replies",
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

### How much does the Hongguo community comment replies API cost?

One call costs $0.035 and returns one page of about 10 comments. Collecting 1,000 comments takes about 100 calls, $3.50 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.035.

### Do I need a Hongguo (Hongguo Short Drama) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Hongguo (Hongguo Short Drama); nothing is fetched with your own Hongguo (Hongguo Short Drama) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Hongguo (Hongguo Short Drama) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Hongguo (Hongguo Short Drama) endpoints

- [Hongguo series index](https://okdata.online/apis/hongguo/series/list/): $0.016 per call · about 500 results per page
- [Hongguo series by genre](https://okdata.online/apis/hongguo/categories/series/list/): $0.016 per call · about 24 results per page
- [Hongguo release calendar](https://okdata.online/apis/hongguo/releases/list/): $0.016 per call · about 100 results per page
- [Hongguo series reviews](https://okdata.online/apis/hongguo/series/reviews/list/): $0.016 per call · about 20 reviews per page
- [Hongguo episode likes and comments](https://okdata.online/apis/hongguo/episodes/metrics/): $0.0035 per call
- [Hongguo episode comments](https://okdata.online/apis/hongguo/episodes/comments/list/): $0.016 per call · about 20 comments per page
- [Hongguo related series](https://okdata.online/apis/hongguo/series/related/list/): $0.016 per call · about 16 results per page
- [Hongguo series seasons](https://okdata.online/apis/hongguo/series/seasons/list/): $0.06 per call · about 10 results per page
- [Hongguo series search](https://okdata.online/apis/hongguo/series/search/): $0.06 per call · about 10 results per page
- [Hongguo community feed](https://okdata.online/apis/hongguo/community/posts/list/): $0.06 per call · about 10 posts per page
- [Hongguo community post](https://okdata.online/apis/hongguo/community/posts/get/): $0.035 per call
- [Hongguo community comments](https://okdata.online/apis/hongguo/community/posts/comments/list/): $0.035 per call · about 10 comments per page
- [Hongguo review and comment replies](https://okdata.online/apis/hongguo/comments/replies/list/): $0.016 per call · about 20 comments per page
- [Hongguo performer's series](https://okdata.online/apis/hongguo/performers/series/list/): $0.016 per call · about 70 results per page
- [Hongguo short-drama charts](https://okdata.online/apis/hongguo/series/trending/): $0.016 per call · about 20 results per page
- [Hongguo series details](https://okdata.online/apis/hongguo/series/get/): $0.0035 per call
- [Hongguo search suggestions](https://okdata.online/apis/hongguo/keywords/related/): $0.0035 per call · about 10 results per page
