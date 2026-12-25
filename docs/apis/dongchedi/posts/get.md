# Dongchedi post API

> One Dongchedi article or video by ID: title, description, author, publish time, reads, likes, comments and shares.

Canonical page: https://okdata.online/apis/dongchedi/posts/get/

- **Endpoint**: `GET /v1/dongchedi/posts/get`
- **ID**: `dongchedi.posts.get`
- **Price**: $0.028 per call
- **Returns**: one Post object (`data.item`)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.028 and returns one post. 1,000 lookups cost $28.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The Dongchedi post ID (group_id), as in its share link. (e.g. `7677400278014149145`) |
| `type` | string: article / video | no | `article` | Whether the post is an article (the default) or a video. |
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
curl -G "https://api.okdata.online/v1/dongchedi/posts/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=7677400278014149145'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/dongchedi/posts/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "7677400278014149145"},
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
const url = new URL('https://api.okdata.online/v1/dongchedi/posts/get');
url.searchParams.set('id', "7677400278014149145");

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
    "capability": "dongchedi.posts.get",
    "id": "7677400278014149145"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Dongchedi post and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "7686085887444582425",
      "url": "https://www.dongchedi.com/article/7686085887444582425",
      "type": "video",
      "title": "买了小米SU7三个月，劝大家别跟风！",
      "text": "买了小米SU7三个月，劝大家别跟风！",
      "lang": "zh",
      "published_at": "2026-11-02T09:30:00Z",
      "author": {
        "id": "2936143349548540",
        "username": null,
        "name": "好学的糯米ya",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "followers": 182300,
        "verified": true
      },
      "metrics": {
        "views": 1250000,
        "likes": 48200,
        "comments": 1312,
        "shares": 2210,
        "favorites": 9650,
        "reposts": null
      },
      "images": null,
      "hashtags": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "dongchedi.posts.get",
    "result_status": "complete",
    "billing": {
      "amount": "0.028",
      "currency": "USD",
      "balance_after": "9.972"
    },
    "unavailable": {
      "metrics.reposts": "platform"
    },
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged; not_found here costs at least $0.028. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Dongchedi post API cost?

One call costs $0.028 and returns one post. 1,000 lookups cost $28.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Dongchedi (懂车帝) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Dongchedi (懂车帝); nothing is fetched with your own Dongchedi (懂车帝) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Dongchedi (懂车帝) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Dongchedi (懂车帝) endpoints

- [Dongchedi post search](https://okdata.online/apis/dongchedi/posts/search/): $0.028 per call · about 10 posts per page
- [Dongchedi account search](https://okdata.online/apis/dongchedi/users/search/): $0.028 per call · about 10 accounts per page
- [Dongchedi account's posts](https://okdata.online/apis/dongchedi/users/posts/list/): $0.028 per call · about 100 posts per page
- [Dongchedi new car launches](https://okdata.online/apis/dongchedi/cars/new/list/): $0.095 per call · about 20 products per page
- [Dongchedi car prices by city](https://okdata.online/apis/dongchedi/cars/prices/list/): $0.06 per call · about 50 results per page
