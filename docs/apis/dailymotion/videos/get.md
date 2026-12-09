# Dailymotion video details API

> One Dailymotion video by its link: title, description, views, likes, comments, length, category, tags, channel and upload time.

Canonical page: https://okdata.online/apis/dailymotion/videos/get/

- **Endpoint**: `GET /v1/dailymotion/videos/get`
- **ID**: `dailymotion.videos.get`
- **Price**: $0.003 per call
- **Returns**: one Post object (`data.item`)
- **Status**: preview
- **Good for**: Content research, Competitor monitoring

## Price

One call costs $0.003 and returns one post. 1,000 lookups cost $3.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The video's Dailymotion link, https://www.dailymotion.com/video/<id>. (e.g. `https://www.dailymotion.com/video/xc24gde`) |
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
curl -G "https://api.okdata.online/v1/dailymotion/videos/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.dailymotion.com/video/xc24gde'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/dailymotion/videos/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.dailymotion.com/video/xc24gde"},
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
const url = new URL('https://api.okdata.online/v1/dailymotion/videos/get');
url.searchParams.set('url', "https://www.dailymotion.com/video/xc24gde");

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
    "capability": "dailymotion.videos.get",
    "url": "https://www.dailymotion.com/video/xc24gde"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Dailymotion video details and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "xc24gde",
      "url": "https://www.dailymotion.com/video/xc24gde",
      "type": "video",
      "title": "College Football Playoff Seeding Scenarios",
      "text": "College Football Playoff Seeding Scenarios",
      "lang": null,
      "published_at": "2026-11-02T09:30:00Z",
      "author": {
        "id": "x27s84g",
        "username": "SportsGrid",
        "name": "SportsGrid",
        "avatar_url": null,
        "followers": null,
        "verified": null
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
        "College Football Playoff"
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "dailymotion.videos.get",
    "result_status": "complete",
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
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

### How much does the Dailymotion video details API cost?

One call costs $0.003 and returns one post. 1,000 lookups cost $3.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Dailymotion account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Dailymotion; nothing is fetched with your own Dailymotion account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Dailymotion does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Dailymotion endpoints

- [Dailymotion video search](https://okdata.online/apis/dailymotion/videos/search/): $0.003 per call · about 10 videos per page
- [Dailymotion video comments](https://okdata.online/apis/dailymotion/videos/comments/list/): $0.003 per call · about 20 comments per page
- [Dailymotion channel profile](https://okdata.online/apis/dailymotion/channels/get/): $0.003 per call
- [Dailymotion channel videos](https://okdata.online/apis/dailymotion/channels/videos/list/): $0.003 per call · about 20 videos per page
