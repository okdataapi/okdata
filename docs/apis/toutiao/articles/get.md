# Toutiao article API

> One Toutiao article by ID or link, with its full text: title, author, time published, reads, likes, comments, shares and saves, and the pictures in it. ext adds the province it was posted from and, for a reprint, the original link.

Canonical page: https://okdata.online/apis/toutiao/articles/get/

- **Endpoint**: `GET /v1/toutiao/articles/get`
- **ID**: `toutiao.articles.get`
- **Price**: $0.0025 per call
- **Returns**: one Post object (`data.item`)
- **Status**: preview
- **Good for**: Content research, Competitor monitoring

## Price

One call costs $0.0025 and returns one post. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The article ID: the digits after /article/ in its toutiao.com link. Give id or url. (e.g. `7450114952884503059`) |
| `url` | string | no |  | Its toutiao.com link (/article/…, /group/… or m.toutiao.com); the ID is read from it. Short m.toutiao.com/is/ share links are not read: open one and copy the full link. (e.g. `https://www.toutiao.com/article/7450114952884503059/`) |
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
curl -G "https://api.okdata.online/v1/toutiao/articles/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=7450114952884503059'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/toutiao/articles/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "7450114952884503059"},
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
const url = new URL('https://api.okdata.online/v1/toutiao/articles/get');
url.searchParams.set('id', "7450114952884503059");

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
    "capability": "toutiao.articles.get",
    "id": "7450114952884503059"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Toutiao article and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "7436185237401447690",
      "url": "https://www.toutiao.com/article/7436185237401447690/",
      "type": "article",
      "title": "两晚山里露营，装备清单都在这了",
      "text": "帐篷和睡袋别省，其他都可以慢慢换。下面按重量从轻到重列一遍。",
      "lang": "zh",
      "published_at": "2026-11-02T09:30:00Z",
      "author": {
        "id": "3876512094",
        "username": null,
        "name": "轻装徒步",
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
        "reposts": 640
      },
      "images": [
        "https://p3-sign.toutiaoimg.com/tos-cn-i-example/cover.webp"
      ],
      "hashtags": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "toutiao.articles.get",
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

### How much does the Toutiao article API cost?

One call costs $0.0025 and returns one post. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Toutiao account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Toutiao; nothing is fetched with your own Toutiao account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Toutiao does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Toutiao endpoints

- [Toutiao creator search on Xingtu](https://okdata.online/apis/toutiao/xingtu/creators/search/): $0.0035 per call · about 20 creators per page
- [Toutiao video](https://okdata.online/apis/toutiao/videos/get/): $0.0025 per call
- [Toutiao comments](https://okdata.online/apis/toutiao/posts/comments/list/): $0.0025 per call · about 20 comments per page
- [Toutiao account profile](https://okdata.online/apis/toutiao/users/get/): $0.0025 per call
- [Toutiao hot board](https://okdata.online/apis/toutiao/trends/list/): $0.0025 per call · about 50 board entries per page
- [Toutiao video transcript](https://okdata.online/apis/toutiao/videos/transcript/get/): $0.06 per call
- [Toutiao comment replies](https://okdata.online/apis/toutiao/comments/replies/list/): $0.035 per call · about 20 comments per page
- [Toutiao search](https://okdata.online/apis/toutiao/posts/search/): $0.022 per call · about 10 posts per page
- [Toutiao account search](https://okdata.online/apis/toutiao/users/search/): $0.022 per call · about 10 accounts per page
- [Toutiao account posts](https://okdata.online/apis/toutiao/users/posts/list/): $0.0025 per call · about 20 posts per page
- [Toutiao search inside an account](https://okdata.online/apis/toutiao/users/posts/search/): $0.0025 per call · about 20 posts per page
