# App Store version history API

> The last 25 versions of an iPhone, iPad or Mac app, newest first, in one answer: each version number (title and id), its release notes (text) and release time.

Canonical page: https://okdata.online/apis/app_store/apps/versions/list/

- **Endpoint**: `GET /v1/app_store/list/app_versions`
- **ID**: `app_store.list.app_versions`
- **Price**: $0.06 per call · about 25 posts per page
- **Returns**: a page of about 25 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Product research

## Price

One call costs $0.06 and returns one page of about 25 posts. Collecting 1,000 posts takes about 40 calls, $2.40 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The app's App Store ID: the digits after id in its apps.apple.com link. Give id or url. (e.g. `6448311069`) |
| `url` | string | no |  | The app's apps.apple.com link; the ID is read from it, and so is the store's country unless country is given. (e.g. `https://apps.apple.com/us/app/chatgpt/id6448311069`) |
| `country` | string | no |  | The store, by two-letter country code (US, GB, JP, CN…): price, ratings and reviews are that store's. Default: the country in url, else US. (e.g. `US`) |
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
curl -G "https://api.okdata.online/v1/app_store/list/app_versions" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=6448311069'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/app_store/list/app_versions",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "6448311069"},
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
const url = new URL('https://api.okdata.online/v1/app_store/list/app_versions');
url.searchParams.set('id', "6448311069");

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
    "capability": "app_store.list.app_versions",
    "id": "6448311069"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use App Store version history and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7301234567890123456",
        "url": "https://example.com/post/7301234567890123456",
        "type": "video",
        "title": "Two nights, one backpack",
        "text": "Everything I packed for two nights in the hills.",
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
          "likes": 48200,
          "comments": 1312,
          "shares": 2210,
          "favorites": 9650,
          "reposts": null
        },
        "images": [
          "https://cdn.example.com/img/1.jpg"
        ],
        "hashtags": [
          "camping",
          "gear"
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
    "capability": "app_store.list.app_versions",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
    },
    "unavailable": {
      "metrics.views": "platform",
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

### How much does the App Store version history API cost?

One call costs $0.06 and returns one page of about 25 posts. Collecting 1,000 posts takes about 40 calls, $2.40 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a App Store account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from App Store; nothing is fetched with your own App Store account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if App Store does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More App Store endpoints

- [App Store app details](https://okdata.online/apis/app_store/apps/get/): $0.0025 per call
- [App Store reviews](https://okdata.online/apis/app_store/apps/reviews/list/): $0.0025 per call · about 50 reviews per page
- [App Store app search](https://okdata.online/apis/app_store/apps/search/): $0.0025 per call · about 20 products per page
- [App Store search suggestions](https://okdata.online/apis/app_store/suggestions/list/): $0.016 per call · about 10 board entries per page
- [App Store privacy labels](https://okdata.online/apis/app_store/apps/privacy/get/): $0.035 per call
- [App Store top charts](https://okdata.online/apis/app_store/charts/apps/list/): $0.007 per call · about 100 products per page
- [App Store similar apps](https://okdata.online/apis/app_store/apps/related/): $0.007 per call · about 10 products per page
- [An App Store developer's apps](https://okdata.online/apis/app_store/developers/apps/list/): $0.007 per call · about 50 products per page
