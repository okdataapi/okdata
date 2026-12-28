# Baidu Tieba forum threads API

> The threads of one Baidu Tieba forum (吧) by its name, about 30 a page: by latest reply (the default), newest first, or only the threads its moderators picked (精品). Each has its ID, link, title, the start of the opening post, its pictures, time, the poster's name and ID, and replies and likes where shown; ext has the time of the last reply and whether the thread is pinned. A short page is not the end.

Canonical page: https://okdata.online/apis/tieba/forums/posts/list/

- **Endpoint**: `GET /v1/tieba/list/forum_posts`
- **ID**: `tieba.list.forum_posts`
- **Price**: $0.095 per call · about 30 posts per page
- **Returns**: a page of about 30 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Content research, Word of mouth

## Price

One call costs $0.095 and returns one page of about 30 posts. Collecting 1,000 posts takes about 34 calls, $3.23 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `forum` | string | yes |  | The forum's name in Chinese without the final 吧, such as 考研. (e.g. `考研`) |
| `sort` | string: latest_reply / newest / featured | no | `latest_reply` | latest_reply: by latest reply (the default); newest: newest threads first; featured: only the threads the moderators picked. |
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
curl -G "https://api.okdata.online/v1/tieba/list/forum_posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'forum=考研'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/tieba/list/forum_posts",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"forum": "考研"},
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
const url = new URL('https://api.okdata.online/v1/tieba/list/forum_posts');
url.searchParams.set('forum', "考研");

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
    "capability": "tieba.list.forum_posts",
    "forum": "考研"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Baidu Tieba forum threads and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "10590000001",
        "url": "https://tieba.baidu.com/p/10590000001",
        "type": "text",
        "title": "两晚徒步线路的装备怎么减重？",
        "text": "第一次走两晚的线路，背包 14 公斤，求吧友帮看看哪些能减。",
        "lang": "zh",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "913000001",
          "username": null,
          "name": "轻装徒步",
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
    "capability": "tieba.list.forum_posts",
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

### How much does the Baidu Tieba forum threads API cost?

One call costs $0.095 and returns one page of about 30 posts. Collecting 1,000 posts takes about 34 calls, $3.23 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.095.

### Do I need a Baidu Tieba account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Baidu Tieba; nothing is fetched with your own Baidu Tieba account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Baidu Tieba does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Baidu Tieba endpoints

- [Baidu Tieba post search](https://okdata.online/apis/tieba/posts/search/): $0.06 per call · about 20 posts per page
- [Baidu Tieba post floors](https://okdata.online/apis/tieba/posts/comments/list/): $0.035 per call · about 20 comments per page
