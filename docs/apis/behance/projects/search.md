# Behance project search API

> Behance projects matching keywords, 24 a page in Behance's own order: title, cover image, views, appreciations (as likes), when it was posted, and the designer or studio that owns it; ext has every co-owner with a profile link, when the project was last updated, its main colors, whether Behance featured it and whether part of it is for subscribers only (premium). Comments, tags, tools and the project's content come with behance.get.project.

Canonical page: https://okdata.online/apis/behance/projects/search/

- **Endpoint**: `GET /v1/behance/search/projects`
- **ID**: `behance.search.projects`
- **Price**: $0.022 per call · about 24 posts per page
- **Returns**: a page of about 24 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Content research, Trend research

## Price

One call costs $0.022 and returns one page of about 24 posts. Collecting 1,000 posts takes about 42 calls, $0.924 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `branding`) |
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
curl -G "https://api.okdata.online/v1/behance/search/projects" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=branding'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/behance/search/projects",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "branding"},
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
const url = new URL('https://api.okdata.online/v1/behance/search/projects');
url.searchParams.set('query', "branding");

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
    "capability": "behance.search.projects",
    "query": "branding"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Behance project search and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "257301831",
        "url": "https://www.behance.net/gallery/257301831/Mosbys-Files",
        "type": "image",
        "title": "Mosby’s Files",
        "text": "Mosby’s Files is a research-driven archive on American modernism, architecture that developed on its own terms.",
        "lang": null,
        "published_at": "2026-10-19T10:00:05Z",
        "author": {
          "id": "Tubik",
          "username": "Tubik",
          "name": "tubik studio",
          "avatar_url": null,
          "followers": null,
          "verified": null
        },
        "metrics": {
          "views": 12315,
          "likes": 974,
          "comments": null,
          "shares": null,
          "favorites": null,
          "reposts": null
        },
        "images": [
          "https://mir-s3-cdn-cf.behance.net/projects/original/f26912257301831.Y3JvcCwxNjcxLDEzMDcsMTExLDU4Mw.png"
        ],
        "hashtags": null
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
    "capability": "behance.search.projects",
    "result_status": "complete",
    "billing": {
      "amount": "0.022",
      "currency": "USD",
      "balance_after": "9.978"
    },
    "unavailable": {
      "metrics.comments": "capability",
      "hashtags": "capability",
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

### How much does the Behance project search API cost?

One call costs $0.022 and returns one page of about 24 posts. Collecting 1,000 posts takes about 42 calls, $0.924 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.022.

### Do I need a Behance account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Behance; nothing is fetched with your own Behance account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Behance does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Behance endpoints

- [Behance project details](https://okdata.online/apis/behance/projects/get/): $0.0025 per call
- [A designer's Behance projects](https://okdata.online/apis/behance/users/projects/list/): $0.012 per call · about 12 posts per page
