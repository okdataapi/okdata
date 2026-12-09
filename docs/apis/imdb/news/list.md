# IMDb news API

> Entertainment news on IMDb by section (top, movies, TV, celebrities): headline, text, image, source and time.

Canonical page: https://okdata.online/apis/imdb/news/list/

- **Endpoint**: `GET /v1/imdb/news/list`
- **ID**: `imdb.news.list`
- **Price**: $0.015 per call · about 20 posts per page
- **Returns**: a page of about 20 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.015 and returns one page of about 20 posts. Collecting 1,000 posts takes about 50 calls, $0.75 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `category` | string: top / movie / tv / celebrity | no | `top` | Which section. |
| `lang` | string: en_US / fr_CA / fr_FR / de_DE / hi_IN / it_IT / pt_BR / es_ES / es_US / es_MX | no | `en_US` | Language and country of the answer. |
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
curl "https://api.okdata.online/v1/imdb/news/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/imdb/news/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/imdb/news/list');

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
    "capability": "imdb.news.list"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use IMDb news and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "ni65512345",
        "url": "https://www.imdb.com/news/ni65512345/",
        "type": "article",
        "title": "Box office: a quiet weekend",
        "text": "Holdovers led a quiet weekend at the box office.",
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
    "capability": "imdb.news.list",
    "result_status": "complete",
    "billing": {
      "amount": "0.015",
      "currency": "USD",
      "balance_after": "9.985"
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

### How much does the IMDb news API cost?

One call costs $0.015 and returns one page of about 20 posts. Collecting 1,000 posts takes about 50 calls, $0.75 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.015.

### Do I need a IMDb account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from IMDb; nothing is fetched with your own IMDb account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if IMDb does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More IMDb endpoints

- [IMDb title details](https://okdata.online/apis/imdb/titles/get/): $0.015 per call
- [IMDb title basics](https://okdata.online/apis/imdb/titles/base/get/): $0.015 per call
- [IMDb extended details](https://okdata.online/apis/imdb/titles/extended/get/): $0.015 per call
- [IMDb title overview](https://okdata.online/apis/imdb/titles/overview/get/): $0.015 per call
- [IMDb top cast and crew](https://okdata.online/apis/imdb/titles/credits/get/): $0.015 per call
- [IMDb plot](https://okdata.online/apis/imdb/titles/plot/get/): $0.015 per call
- [IMDb "Did you know"](https://okdata.online/apis/imdb/titles/trivia/get/): $0.015 per call
- [IMDb critic reviews summary](https://okdata.online/apis/imdb/titles/critics/get/): $0.015 per call
- [IMDb awards summary](https://okdata.online/apis/imdb/titles/awards/get/): $0.015 per call
- [IMDb user reviews summary](https://okdata.online/apis/imdb/titles/user_reviews/get/): $0.015 per call
- [IMDb box office](https://okdata.online/apis/imdb/titles/box_office/get/): $0.015 per call
- [IMDb release expectation](https://okdata.online/apis/imdb/titles/release/get/): $0.015 per call
- [IMDb countries of origin](https://okdata.online/apis/imdb/titles/countries/get/): $0.015 per call
- [IMDb contribution questions](https://okdata.online/apis/imdb/titles/contribution_questions/get/): $0.015 per call
- [IMDb "More like this"](https://okdata.online/apis/imdb/titles/similar/list/): $0.015 per call · about 12 results per page
- [IMDb Top 250](https://okdata.online/apis/imdb/charts/titles/list/): $0.015 per call · about 250 results per page
- [IMDb streaming picks](https://okdata.online/apis/imdb/streaming/titles/list/): $0.015 per call · about 20 results per page
