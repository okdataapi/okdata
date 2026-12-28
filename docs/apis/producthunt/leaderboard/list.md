# Product Hunt leaderboard (week, month, year) API

> The top 50 launches of one week (the default), month or year on Product Hunt's leaderboard, the current one or a past one from 2026 on: the place (ext.rank; tied launches share one), name, tagline, link, a link to the website (ext.website), picture, upvotes (metrics.likes) and comments as counted at ext.counted_at (so the places need not follow the upvotes), launch time, and the period's name (ext.period_label). producthunt.products.trending has the launches of the last 1, 7 or 30 days without upvotes, comments or pictures; this is Product Hunt's own leaderboard for a calendar week, month or year. Who made or upvoted a launch is never given.

Canonical page: https://okdata.online/apis/producthunt/leaderboard/list/

- **Endpoint**: `GET /v1/producthunt/list/leaderboard`
- **ID**: `producthunt.list.leaderboard`
- **Price**: $0.06 per call · about 50 posts per page
- **Returns**: a page of about 50 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Trend research, Product research

## Price

One call costs $0.06 and returns one page of about 50 posts. Collecting 1,000 posts takes about 20 calls, $1.20 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `period` | string: weekly / monthly / yearly | no |  | Which leaderboard: weekly, monthly or yearly. Left out: the kind of period date names (2026-11 a month, 2026 a year), else weekly. |
| `date` | string | no |  | A day in the period you want (YYYY-MM-DD), or the period itself: 2026-W51 for a week, 2026-11 for a month, 2026 for a year. From 2026 on; left out: the current period. (e.g. `2026-12-21`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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
curl "https://api.okdata.online/v1/producthunt/list/leaderboard" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/producthunt/list/leaderboard",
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
const url = new URL('https://api.okdata.online/v1/producthunt/list/leaderboard');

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
    "capability": "producthunt.list.leaderboard"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Product Hunt leaderboard (week, month, year) and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "trailkit",
        "url": "https://www.producthunt.com/products/trailkit",
        "type": "text",
        "title": "Trail Kit",
        "text": "Plan a two-night hike and pack the lightest kit",
        "lang": "en",
        "published_at": "2026-11-02T09:30:00Z",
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
          "likes": 48200,
          "comments": 1312,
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
    "capability": "producthunt.list.leaderboard",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### How much does the Product Hunt leaderboard (week, month, year) API cost?

One call costs $0.06 and returns one page of about 50 posts. Collecting 1,000 posts takes about 20 calls, $1.20 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a Product Hunt account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Product Hunt; nothing is fetched with your own Product Hunt account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Product Hunt does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Product Hunt endpoints

- [Product Hunt top launches](https://okdata.online/apis/producthunt/products/trending/): $0.0035 per call · about 20 products per page
- [Product Hunt product details](https://okdata.online/apis/producthunt/products/get/): $0.007 per call
- [Product Hunt product reviews](https://okdata.online/apis/producthunt/products/reviews/list/): $0.0035 per call · about 20 reviews per page
- [Product Hunt launches by category](https://okdata.online/apis/producthunt/categories/products/list/): $0.06 per call · about 50 products per page
