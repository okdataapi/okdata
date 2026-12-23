# Douban group topics API

> Topics in one Douban group, 20 a page, latest activity first with pinned topics at the top of the first page: title, link, poster, posting time, replies and likes; ext has the cover and whether it is an elite topic.

Canonical page: https://okdata.online/apis/douban/groups/topics/list/

- **Endpoint**: `GET /v1/douban/list/group_topics`
- **ID**: `douban.list.group_topics`
- **Price**: $0.06 per call · about 20 posts per page
- **Returns**: a page of about 20 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Word of mouth, Content research

## Price

One call costs $0.06 and returns one page of about 20 posts. Collecting 1,000 posts takes about 50 calls, $3.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The group: its number (douban.com/group/<number>) or its link. (e.g. `692275`) |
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
curl -G "https://api.okdata.online/v1/douban/list/group_topics" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=692275'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/douban/list/group_topics",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "692275"},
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
const url = new URL('https://api.okdata.online/v1/douban/list/group_topics');
url.searchParams.set('id', "692275");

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
    "capability": "douban.list.group_topics",
    "id": "692275"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Douban group topics and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7301234567890123456",
        "url": "https://example.com/post/7301234567890123456",
        "type": "video",
        "title": "Two nights, one backpack",
        "text": "Everything I packed for two nights in the hills.",
        "lang": "en",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "MS4wLjABAAAAx7",
          "username": "trailkit",
          "name": "Trail Kit",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 182300,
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
        "images": [
          "https://cdn.example.com/img/1.jpg"
        ],
        "hashtags": [
          "camping",
          "gear"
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
    "capability": "douban.list.group_topics",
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

### How much does the Douban group topics API cost?

One call costs $0.06 and returns one page of about 20 posts. Collecting 1,000 posts takes about 50 calls, $3.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a Douban Movie account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Douban Movie; nothing is fetched with your own Douban Movie account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Douban Movie does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Douban Movie endpoints

- [Douban hot movies](https://okdata.online/apis/douban/movies/trending/): $0.035 per call · about 20 results per page
- [Douban hot TV series](https://okdata.online/apis/douban/tv/trending/): $0.035 per call · about 20 results per page
- [Douban title details](https://okdata.online/apis/douban/titles/get/): $0.035 per call
- [Douban long reviews](https://okdata.online/apis/douban/titles/reviews/list/): $0.035 per call · about 20 reviews per page
- [Douban review full text](https://okdata.online/apis/douban/reviews/get/): $0.035 per call
- [Douban short comments](https://okdata.online/apis/douban/titles/comments/list/): $0.035 per call · about 20 reviews per page
- [Douban official charts](https://okdata.online/apis/douban/charts/titles/list/): $0.016 per call · about 20 results per page
- [Douban group profile](https://okdata.online/apis/douban/groups/get/): $0.0025 per call
- [Douban group topic](https://okdata.online/apis/douban/groups/topics/get/): $0.0035 per call
- [Douban group topic replies](https://okdata.online/apis/douban/groups/topics/replies/list/): $0.0035 per call · about 100 comments per page
