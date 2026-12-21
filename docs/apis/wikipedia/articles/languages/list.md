# Wikipedia article in other languages API

> The other language editions that have the same Wikipedia article, in one call: the language code, the article's title and link there, and the language's name in English and in itself. Up to 100 editions in language-code order, so an article in more languages than that stops partway through the alphabet. Handy for localized names of brands, places and products.

Canonical page: https://okdata.online/apis/wikipedia/articles/languages/list/

- **Endpoint**: `GET /v1/wikipedia/list/article_languages`
- **ID**: `wikipedia.list.article_languages`
- **Price**: $0.0025 per call · about 100 posts per page
- **Returns**: a page of about 100 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.0025 and returns one page of about 100 posts. Collecting 1,000 posts takes about 10 calls, $0.025 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | A Wikipedia article link in any language. (e.g. `https://en.wikipedia.org/wiki/Singapore`) |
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
curl -G "https://api.okdata.online/v1/wikipedia/list/article_languages" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://en.wikipedia.org/wiki/Singapore'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/wikipedia/list/article_languages",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://en.wikipedia.org/wiki/Singapore"},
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
const url = new URL('https://api.okdata.online/v1/wikipedia/list/article_languages');
url.searchParams.set('url', "https://en.wikipedia.org/wiki/Singapore");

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
    "capability": "wikipedia.list.article_languages",
    "url": "https://en.wikipedia.org/wiki/Singapore"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Wikipedia article in other languages and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "27318",
        "url": "https://en.wikipedia.org/wiki/Singapore",
        "type": "article",
        "title": "Singapore",
        "text": "Singapore, officially the Republic of Singapore, is an island country and city-state in Southeast Asia.",
        "lang": "en",
        "published_at": null,
        "author": {
          "id": "",
          "username": null,
          "name": null,
          "avatar_url": null,
          "followers": null,
          "verified": null
        },
        "metrics": {
          "views": null,
          "likes": null,
          "comments": null,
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
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "wikipedia.list.article_languages",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
    },
    "unavailable": {
      "metrics.views": "platform",
      "metrics.likes": "platform",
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

### How much does the Wikipedia article in other languages API cost?

One call costs $0.0025 and returns one page of about 100 posts. Collecting 1,000 posts takes about 10 calls, $0.025 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a Wikipedia account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Wikipedia; nothing is fetched with your own Wikipedia account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Wikipedia does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Wikipedia endpoints

- [Wikipedia article search](https://okdata.online/apis/wikipedia/articles/search/): $0.19 per call · about 20 articles per page
- [Wikipedia category members](https://okdata.online/apis/wikipedia/categories/members/list/): $0.19 per call · about 50 posts per page
- [Wikipedia article](https://okdata.online/apis/wikipedia/articles/get/): $0.0025 per call
- [Wikipedia article summary](https://okdata.online/apis/wikipedia/articles/summary/get/): $0.0025 per call
