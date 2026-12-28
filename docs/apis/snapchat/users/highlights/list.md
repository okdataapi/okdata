# Snapchat story highlights API

> The highlights a public creator has saved on their Snapchat profile, one row each: title, link, when it was posted, the cover picture (images) and the creator, with how many snaps it holds (ext.snap_count) and every snap in it (ext.snaps: id, type image or video, file link and thumbnail). The story up right now is snapchat.list.user_stories. Private accounts are not available.

Canonical page: https://okdata.online/apis/snapchat/users/highlights/list/

- **Endpoint**: `GET /v1/snapchat/list/user_highlights`
- **ID**: `snapchat.list.user_highlights`
- **Price**: $0.0035 per call · about 32 posts per page
- **Returns**: a page of about 32 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Content research, Competitor monitoring

## Price

One call costs $0.0035 and returns one page of about 32 posts. Collecting 1,000 posts takes about 32 calls, $0.112 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `username` | string | yes |  | The Snapchat handle (the part after snapchat.com/add/ or snapchat.com/@), with or without @, or the profile link. (e.g. `mrbeast`) |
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
curl -G "https://api.okdata.online/v1/snapchat/list/user_highlights" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'username=mrbeast'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/snapchat/list/user_highlights",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"username": "mrbeast"},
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
const url = new URL('https://api.okdata.online/v1/snapchat/list/user_highlights');
url.searchParams.set('username', "mrbeast");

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
    "capability": "snapchat.list.user_highlights",
    "username": "mrbeast"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Snapchat story highlights and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "W7_EDlXWTBiXAEEniNoMPwAAYdW94bXd5dmF5AYv9OiSkAYv9OiP4AAAAAQ",
        "url": "https://www.snapchat.com/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYdW94bXd5dmF5AYv9OiSkAYv9OiP4AAAAAQ",
        "type": "video",
        "title": null,
        "text": "Packing the sled in a whiteout #camping",
        "lang": null,
        "published_at": "2026-11-23T17:28:47Z",
        "author": {
          "id": "trailkit",
          "username": "trailkit",
          "name": "Trail Kit",
          "avatar_url": null,
          "followers": null,
          "verified": null
        },
        "metrics": {
          "views": 313679,
          "likes": null,
          "comments": null,
          "shares": 1376,
          "favorites": null,
          "reposts": null
        },
        "images": [
          "https://cf-st.sc-cdn.net/d/trailkit-spotlight.256.IRZXSOY"
        ],
        "hashtags": [
          "camping"
        ]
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
    "capability": "snapchat.list.user_highlights",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
    },
    "unavailable": {
      "metrics.likes": "platform",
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

### How much does the Snapchat story highlights API cost?

One call costs $0.0035 and returns one page of about 32 posts. Collecting 1,000 posts takes about 32 calls, $0.112 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Snapchat account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Snapchat; nothing is fetched with your own Snapchat account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Snapchat does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Snapchat endpoints

- [Snapchat creator profile](https://okdata.online/apis/snapchat/users/get/): $0.0035 per call
- [Snapchat public stories](https://okdata.online/apis/snapchat/users/stories/list/): $0.0035 per call · about 50 posts per page
- [Snapchat creator Spotlight videos](https://okdata.online/apis/snapchat/users/videos/list/): $0.005 per call · about 20 videos per page
- [Snapchat Spotlight video](https://okdata.online/apis/snapchat/videos/get/): $0.0035 per call
