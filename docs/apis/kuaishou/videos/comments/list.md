# Kuaishou video comments API

> Top-level comments on a video: text, commenter, likes, time posted and IP location. The first page is bigger, often 30 to 40: Kuaishou's featured comments, then the newest; later pages hold about 20 each, newest first. A featured comment can come again on a later page, so dedupe by id.

Canonical page: https://okdata.online/apis/kuaishou/videos/comments/list/

- **Endpoint**: `GET /v1/kuaishou/list/video_comments`
- **ID**: `kuaishou.list.video_comments`
- **Price**: $0.0025 per call · about 20 comments per page
- **Returns**: a page of about 20 comments (`data.items`, Comment objects)
- **Status**: preview
- **Good for**: Word of mouth

## Price

One call costs $0.0025 and returns one page of about 20 comments. Collecting 1,000 comments takes about 50 calls, $0.125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The video ID: the 3x… part of the web link. Give id or url. (e.g. `3xv88urbnic5abk`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://www.kuaishou.com/short-video/3xv88urbnic5abk`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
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
curl -G "https://api.okdata.online/v1/kuaishou/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=3xv88urbnic5abk'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/kuaishou/list/video_comments",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "3xv88urbnic5abk"},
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
const url = new URL('https://api.okdata.online/v1/kuaishou/list/video_comments');
url.searchParams.set('id', "3xv88urbnic5abk");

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
    "capability": "kuaishou.list.video_comments",
    "id": "3xv88urbnic5abk"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Kuaishou video comments, read the first two pages and sum up what people praise and complain about.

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
          "id": "1096637401",
          "username": "qingzhuang_tubu",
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
    "capability": "kuaishou.list.video_comments",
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

### How much does the Kuaishou video comments API cost?

One call costs $0.0025 and returns one page of about 20 comments. Collecting 1,000 comments takes about 50 calls, $0.125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a Kuaishou account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Kuaishou; nothing is fetched with your own Kuaishou account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Kuaishou does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Kuaishou endpoints

- [Kuaishou video search](https://okdata.online/apis/kuaishou/videos/search/): $0.022 per call · about 10 videos per page
- [Kuaishou video detail](https://okdata.online/apis/kuaishou/videos/get/): $0.0025 per call
- [Kuaishou comment replies](https://okdata.online/apis/kuaishou/comments/replies/list/): $0.0025 per call · about 20 comments per page
- [Kuaishou account profile](https://okdata.online/apis/kuaishou/users/get/): $0.022 per call
- [Kuaishou account search](https://okdata.online/apis/kuaishou/users/search/): $0.022 per call · about 20 accounts per page
- [Kuaishou account videos](https://okdata.online/apis/kuaishou/users/videos/list/): $0.022 per call · about 20 videos per page
- [Kuaishou hot list](https://okdata.online/apis/kuaishou/trends/list/): $0.0025 per call · about 51 board entries per page
- [Kuaishou account live status](https://okdata.online/apis/kuaishou/live/users/get/): $0.0025 per call
- [Kuaishou live boards](https://okdata.online/apis/kuaishou/live/rooms/trending/): $0.0025 per call · about 50 results per page
- [Kuaishou shopping board: hot products](https://okdata.online/apis/kuaishou/live/products/trending/): $0.0025 per call · about 50 products per page
- [Kuaishou video transcript](https://okdata.online/apis/kuaishou/videos/transcript/get/): $0.06 per call
- [Kuaishou video files](https://okdata.online/apis/kuaishou/videos/media/get/): $0.0025 per call
- [Kuaishou themed hot boards](https://okdata.online/apis/kuaishou/hotspots/list/): $0.0025 per call · about 50 board entries per page
- [Kuaishou brand board](https://okdata.online/apis/kuaishou/brands/trending/): $0.0025 per call · about 50 board entries per page
- [Kuaishou music chart](https://okdata.online/apis/kuaishou/music/trending/): $0.0025 per call · about 25 results per page
- [Kuaishou live room search](https://okdata.online/apis/kuaishou/live/search/): $0.022 per call · about 10 results per page
- [Kuaishou hot people board](https://okdata.online/apis/kuaishou/users/trending/): $0.0025 per call · about 50 accounts per page
- [Kuaishou featured feed](https://okdata.online/apis/kuaishou/home/videos/list/): $0.0025 per call · about 4 videos per page
- [Kuaishou music search](https://okdata.online/apis/kuaishou/music/search/): $0.022 per call · about 48 results per page
- [Kuaishou picture post search](https://okdata.online/apis/kuaishou/images/search/): $0.022 per call · about 20 posts per page
- [Kuaishou shop product](https://okdata.online/apis/kuaishou/products/get/): $0.035 per call
- [Kuaishou product photo reviews](https://okdata.online/apis/kuaishou/products/reviews/list/): $0.035 per call · about 10 reviews per page
- [Kuaishou shop profile](https://okdata.online/apis/kuaishou/shops/get/): $0.012 per call
