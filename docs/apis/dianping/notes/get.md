# Dianping review note API

> One Dianping review note (探店笔记) by ID or link: title, full text, photos, likes, comments and time, without who wrote it; ext has the shops it is about, the notes the page recommends next and the video if it has one.

Canonical page: https://okdata.online/apis/dianping/notes/get/

- **Endpoint**: `GET /v1/dianping/get/note`
- **ID**: `dianping.get.note`
- **Price**: $0.035 per call
- **Returns**: one Post object (`data.item`)
- **Status**: preview
- **Good for**: Word of mouth, Content research

## Price

One call costs $0.035 and returns one post. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The Dianping note ID. Give id or url. (e.g. `2414585861`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://m.dianping.com/discovery/2414585861`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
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
curl -G "https://api.okdata.online/v1/dianping/get/note" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=2414585861'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/dianping/get/note",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "2414585861"},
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
const url = new URL('https://api.okdata.online/v1/dianping/get/note');
url.searchParams.set('id', "2414585861");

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
    "capability": "dianping.get.note",
    "id": "2414585861"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Dianping review note and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "2414585861",
      "url": "https://m.dianping.com/discovery/2414585861",
      "type": "image",
      "title": "火热火锅情～",
      "text": "之前在老店吃过，新店地方更大，晚上在院子里吹着小风吃火锅很舒服。",
      "lang": "zh",
      "published_at": "2026-11-02T09:30:00Z",
      "author": {
        "id": "",
        "username": null,
        "name": null,
        "avatar_url": null,
        "followers": 182300,
        "verified": true
      },
      "metrics": {
        "views": null,
        "likes": 48200,
        "comments": 1312,
        "shares": null,
        "favorites": null,
        "reposts": null
      },
      "images": [
        "https://qcloud.dpfile.com/pc/example.jpg"
      ],
      "hashtags": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "dianping.get.note",
    "result_status": "complete",
    "billing": {
      "amount": "0.035",
      "currency": "USD",
      "balance_after": "9.965"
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

### How much does the Dianping review note API cost?

One call costs $0.035 and returns one post. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Dianping (大众点评) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Dianping (大众点评); nothing is fetched with your own Dianping (大众点评) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Dianping (大众点评) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Dianping (大众点评) endpoints

- [Dianping shop details](https://okdata.online/apis/dianping/shops/get/): $0.007 per call
- [Dianping shop search by name](https://okdata.online/apis/dianping/shops/search/): $0.06 per call · about 5 results per page
- [Dianping Must-Eat List](https://okdata.online/apis/dianping/must_eat/shops/list/): $0.06 per call · about 157 results per page
- [Dianping Must-Eat List cities](https://okdata.online/apis/dianping/must_eat/cities/list/): $0.007 per call · about 264 results per page
- [Dianping Must-Play List](https://okdata.online/apis/dianping/must_play/places/list/): $0.06 per call · about 101 results per page
- [Dianping Must-Play List cities](https://okdata.online/apis/dianping/must_play/cities/list/): $0.007 per call · about 230 results per page
- [Dianping Must-Stay List](https://okdata.online/apis/dianping/must_stay/hotels/list/): $0.06 per call · about 47 results per page
- [Dianping Must-Stay List cities](https://okdata.online/apis/dianping/must_stay/cities/list/): $0.007 per call · about 33 results per page
- [Dianping hot ranking](https://okdata.online/apis/dianping/rankings/shops/list/): $0.06 per call · about 18 results per page
- [Dianping hot ranking by area](https://okdata.online/apis/dianping/rankings/areas/list/): $0.007 per call · about 10 results per page
