# Kick replay (VOD) API

> One Kick replay by link: title, views, length (ext.duration_seconds), category, language, thumbnail, a playable video link, when the stream started and when the replay expires (ext.expires_at), and the channel.

Canonical page: https://okdata.online/apis/kick/videos/get/

- **Endpoint**: `GET /v1/kick/get/video`
- **ID**: `kick.get.video`
- **Price**: $0.005 per call
- **Returns**: one Post object (`data.item`)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.005 and returns one post. 1,000 lookups cost $5.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The replay link, https://kick.com/<channel>/videos/<id>. (e.g. `https://kick.com/asmongold/videos/01a228a3-c070-7664-8e35-4bbcc7de7265`) |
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
curl -G "https://api.okdata.online/v1/kick/get/video" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://kick.com/asmongold/videos/01a228a3-c070-7664-8e35-4bbcc7de7265'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/kick/get/video",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://kick.com/asmongold/videos/01a228a3-c070-7664-8e35-4bbcc7de7265"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["id"], row["metrics"]["likes"], row["text"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/kick/get/video');
url.searchParams.set('url', "https://kick.com/asmongold/videos/01a228a3-c070-7664-8e35-4bbcc7de7265");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "kick.get.video",
    "url": "https://kick.com/asmongold/videos/01a228a3-c070-7664-8e35-4bbcc7de7265"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Kick replay (VOD) and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "clip_01JGJHB6CEVFCQRYTVPM8DW892",
      "url": "https://kick.com/trailkit/clips/clip_01JGJHB6CEVFCQRYTVPM8DW892",
      "type": "video",
      "title": "Packing the sled in a whiteout",
      "text": "",
      "lang": null,
      "published_at": "2026-12-17T18:41:01Z",
      "author": {
        "id": "trailkit",
        "username": "trailkit",
        "name": "TrailKit",
        "avatar_url": null,
        "followers": null,
        "verified": null
      },
      "metrics": {
        "views": 13206,
        "likes": 12,
        "comments": null,
        "shares": null,
        "favorites": null,
        "reposts": null
      },
      "images": [
        "https://clips.kick.com/clips/7a/clip_01JGJHB6CEVFCQRYTVPM8DW892/thumbnail.webp"
      ],
      "hashtags": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "kick.get.video",
    "result_status": "complete",
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
    },
    "unavailable": {
      "metrics.comments": "platform",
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

### How much does the Kick replay (VOD) API cost?

One call costs $0.005 and returns one post. 1,000 lookups cost $5.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Kick account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Kick; nothing is fetched with your own Kick account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Kick does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Kick endpoints

- [Kick streamer live status](https://okdata.online/apis/kick/live/users/get/): $0.005 per call
- [Kick channel follower count](https://okdata.online/apis/kick/users/get/): $0.005 per call
- [Kick clip](https://okdata.online/apis/kick/clips/get/): $0.005 per call
