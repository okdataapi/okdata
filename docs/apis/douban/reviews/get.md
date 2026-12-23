# Douban review full text API

> One Douban long-form review in full by review ID, with stars, time and likes. The reviewer is not named.

Canonical page: https://okdata.online/apis/douban/reviews/get/

- **Endpoint**: `GET /v1/douban/reviews/get`
- **ID**: `douban.reviews.get`
- **Price**: $0.035 per call
- **Returns**: one Review object (`data.item`)
- **Status**: preview
- **Good for**: Word of mouth

## Price

One call costs $0.035 and returns one review. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The review ID: id in douban.titles.reviews.list, or the number in movie.douban.com/review/<id>/. (e.g. `17051234`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Review](https://okdata.online/docs/objects/review/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Review ID. |
| `product_id` | string | ID of the product reviewed. |
| `rating` | number \| null | Stars, 1 to 5. |
| `text` | string | Review text; empty when the buyer left only stars. |
| `translation` | string \| null | The review in English, as the store translates it; null where the store gives no translation. |
| `published_at` | string \| null | When it was posted, ISO 8601 in UTC (a day for platforms that show only the date). |
| `author_name` | string \| null | Reviewer name as the shop shows it, often masked. |
| `variant` | string \| null | The variant bought. |
| `images` | string[] \| null | Photos attached to the review. |
| `likes` | integer \| null | Likes on the review. |
| `verified_purchase` | boolean \| null | Whether the shop marks it as a verified purchase. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/douban/reviews/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=17051234'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/douban/reviews/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "17051234"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["rating"], row["text"][:80])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/douban/reviews/get');
url.searchParams.set('id', "17051234");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.rating, row.text.slice(0, 80));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "douban.reviews.get",
    "id": "17051234"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Douban review full text, read the first two pages and sum up what buyers like and what they complain about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "17051234",
      "product_id": "37657706",
      "rating": 4,
      "text": "节奏舒服，结尾克制。",
      "translation": null,
      "published_at": "2026-11-20T12:00:00Z",
      "author_name": null,
      "variant": null,
      "images": null,
      "likes": 12,
      "verified_purchase": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "douban.reviews.get",
    "result_status": "complete",
    "billing": {
      "amount": "0.035",
      "currency": "USD",
      "balance_after": "9.965"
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

### How much does the Douban review full text API cost?

One call costs $0.035 and returns one review. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Douban Movie account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Douban Movie; nothing is fetched with your own Douban Movie account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Douban Movie does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Douban Movie endpoints

- [Douban hot movies](https://okdata.online/apis/douban/movies/trending/): $0.035 per call · about 20 results per page
- [Douban hot TV series](https://okdata.online/apis/douban/tv/trending/): $0.035 per call · about 20 results per page
- [Douban title details](https://okdata.online/apis/douban/titles/get/): $0.035 per call
- [Douban long reviews](https://okdata.online/apis/douban/titles/reviews/list/): $0.035 per call · about 20 reviews per page
- [Douban short comments](https://okdata.online/apis/douban/titles/comments/list/): $0.035 per call · about 20 reviews per page
- [Douban official charts](https://okdata.online/apis/douban/charts/titles/list/): $0.016 per call · about 20 results per page
- [Douban group profile](https://okdata.online/apis/douban/groups/get/): $0.0025 per call
- [Douban group topics](https://okdata.online/apis/douban/groups/topics/list/): $0.06 per call · about 20 posts per page
- [Douban group topic](https://okdata.online/apis/douban/groups/topics/get/): $0.0035 per call
- [Douban group topic replies](https://okdata.online/apis/douban/groups/topics/replies/list/): $0.0035 per call · about 100 comments per page
