# A Rumble channel's videos API

> One Rumble channel's videos, the most recent first, 10 a page: title, the channel with its followers and verified mark, views, upvotes (metrics.likes) and downvotes (ext.dislikes), comments, length (ext.duration_seconds), tags, whether it is live or a short, thumbnail, time and link.

Canonical page: https://okdata.online/apis/rumble/channels/videos/list/

- **Endpoint**: `GET /v1/rumble/list/channel_videos`
- **ID**: `rumble.list.channel_videos`
- **Price**: $0.0035 per call · about 10 videos per page
- **Returns**: a page of about 10 videos (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Content research

## Price

One call costs $0.0035 and returns one page of about 10 videos. Collecting 1,000 videos takes about 100 calls, $0.35 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The channel's Rumble link, https://rumble.com/c/<name> or https://rumble.com/user/<name>. (e.g. `https://rumble.com/c/WWE`) |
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
curl -G "https://api.okdata.online/v1/rumble/list/channel_videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://rumble.com/c/WWE'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/rumble/list/channel_videos",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://rumble.com/c/WWE"},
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
const url = new URL('https://api.okdata.online/v1/rumble/list/channel_videos');
url.searchParams.set('url', "https://rumble.com/c/WWE");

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
    "capability": "rumble.list.channel_videos",
    "url": "https://rumble.com/c/WWE"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use A Rumble channel's videos and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "v7k3uqs",
        "url": "https://rumble.com/v7k3uqs-big-cass-looks-to-dominate-saquon-shugars-wwe-main-event-highlights-dec.-17.html",
        "type": "video",
        "title": "Big Cass looks to dominate Saquon Shugars: WWE Main Event highlights",
        "text": "",
        "lang": null,
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "WWE",
          "username": "WWE",
          "name": "WWE",
          "avatar_url": null,
          "followers": 58234,
          "verified": true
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
        "hashtags": [
          "Wrestling",
          "WWE",
          "Sports"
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
    "capability": "rumble.list.channel_videos",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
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

### How much does the A Rumble channel's videos API cost?

One call costs $0.0035 and returns one page of about 10 videos. Collecting 1,000 videos takes about 100 calls, $0.35 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Rumble account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Rumble; nothing is fetched with your own Rumble account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Rumble does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Rumble endpoints

- [Rumble video details](https://okdata.online/apis/rumble/videos/get/): $0.0035 per call
- [Rumble video search](https://okdata.online/apis/rumble/videos/search/): $0.0035 per call · about 10 videos per page
- [Rumble trending videos](https://okdata.online/apis/rumble/videos/trending/): $0.0035 per call · about 10 videos per page
- [Rumble video comments](https://okdata.online/apis/rumble/videos/comments/list/): $0.0035 per call · about 25 comments per page
- [Rumble channel profile](https://okdata.online/apis/rumble/channels/get/): $0.0035 per call
