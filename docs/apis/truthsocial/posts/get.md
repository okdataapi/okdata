# Truth Social post API

> One Truth Social post by link: its text, language, picture and video links, hashtags, when it was posted, replies, reposts and likes, whether it is a reply (ext.reply_to) or a repost (ext.is_repost), and the author with followers and verification. Truth Social shows only prominent accounts without signing in (public figures such as @realDonaldTrump); other accounts answer not found.

Canonical page: https://okdata.online/apis/truthsocial/posts/get/

- **Endpoint**: `GET /v1/truthsocial/get/post`
- **ID**: `truthsocial.get.post`
- **Price**: $0.0035 per call
- **Returns**: one Post object (`data.item`)
- **Status**: preview
- **Good for**: Content research, Competitor monitoring

## Price

One call costs $0.0035 and returns one post. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The post's link, https://truthsocial.com/@<account>/<post ID> (with or without /posts/ before the ID). (e.g. `https://truthsocial.com/@realDonaldTrump/117006290013696288`) |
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
curl -G "https://api.okdata.online/v1/truthsocial/get/post" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://truthsocial.com/@realDonaldTrump/117006290013696288'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/truthsocial/get/post",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://truthsocial.com/@realDonaldTrump/117006290013696288"},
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
const url = new URL('https://api.okdata.online/v1/truthsocial/get/post');
url.searchParams.set('url', "https://truthsocial.com/@realDonaldTrump/117006290013696288");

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
    "capability": "truthsocial.get.post",
    "url": "https://truthsocial.com/@realDonaldTrump/117006290013696288"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Truth Social post and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "117826655702262998",
      "url": "https://truthsocial.com/@trailkit/117826655702262998",
      "type": "image",
      "title": null,
      "text": "First snow on the ridge this morning. Trail opens at 7.",
      "lang": "en",
      "published_at": "2026-12-21T22:28:05Z",
      "author": {
        "id": "107780257626128497",
        "username": "trailkit",
        "name": "Trail Kit",
        "avatar_url": null,
        "followers": 182300,
        "verified": true
      },
      "metrics": {
        "views": null,
        "likes": 13767,
        "comments": 1635,
        "shares": null,
        "favorites": null,
        "reposts": 2864
      },
      "images": [
        "https://static-assets-1.truthsocial.com/tmtg:prime-ts-assets/media_attachments/files/117/826/655/154/237/936/original/ridge.jpeg"
      ],
      "hashtags": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "truthsocial.get.post",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
    },
    "unavailable": {
      "metrics.views": "platform",
      "metrics.shares": "platform",
      "metrics.favorites": "platform"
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

### How much does the Truth Social post API cost?

One call costs $0.0035 and returns one post. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Truth Social account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Truth Social; nothing is fetched with your own Truth Social account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Truth Social does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Truth Social endpoints

- [Truth Social account](https://okdata.online/apis/truthsocial/users/get/): $0.0035 per call
- [Truth Social account posts](https://okdata.online/apis/truthsocial/users/posts/list/): $0.0035 per call · about 20 posts per page
- [Truth Social account replies](https://okdata.online/apis/truthsocial/users/replies/list/): $0.0035 per call · about 20 posts per page
- [Truth Social trending posts](https://okdata.online/apis/truthsocial/posts/trending/): $0.0035 per call · about 20 posts per page
