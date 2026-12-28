# JD.com product reviews API

> Buyers' reviews of one JD.com product, 10 a page: stars, text, time, the variant bought, pictures and how many found it useful; ext has how many replies it has, whether it is pinned, the buyer's follow-up review and its time where there is one, and the product's review counts by kind (all, positive, neutral, negative and, where shown, with photos, videos or follow-ups) with its good-review rate. Can keep only positive, neutral or negative reviews or those with photos, videos or follow-ups, and put the newest first. Reviews of the product's other variants come too (product_id is the variant reviewed). Who wrote a review is never given.

Canonical page: https://okdata.online/apis/jd/products/reviews/list/

- **Endpoint**: `GET /v1/jd/list/product_reviews`
- **ID**: `jd.list.product_reviews`
- **Price**: $0.035 per call · about 10 reviews per page
- **Returns**: a page of about 10 reviews (`data.items`, Review objects)
- **Status**: preview
- **Good for**: Word of mouth, Product research

## Price

One call costs $0.035 and returns one page of about 10 reviews. Collecting 1,000 reviews takes about 100 calls, $3.50 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The product ID, the number in item.jd.com/<ID>.html. (e.g. `100012043978`) |
| `filter` | string: all / positive / neutral / negative / with_photos / with_videos / with_followup | no | `all` | Which reviews: all (the default), positive, neutral, negative, with_photos, with_videos or with_followup. |
| `sort` | string: default / newest | no | `default` | JD's own order (the default) or newest first. |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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
curl -G "https://api.okdata.online/v1/jd/list/product_reviews" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=100012043978'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/jd/list/product_reviews",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "100012043978"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["rating"], row["text"][:80])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/jd/list/product_reviews');
url.searchParams.set('id', "100012043978");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.rating, row.text.slice(0, 80));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "jd.list.product_reviews",
    "id": "100012043978"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use JD.com product reviews, read the first two pages and sum up what buyers like and what they complain about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7667220239340095245",
        "product_id": "1732296652516463425",
        "rating": 5,
        "text": "Charges on the USB in my car. Excellent for coffee on the go.",
        "translation": "Great grinder, the espresso comes out much better.",
        "published_at": "2026-07-27T14:10:24Z",
        "author_name": "T** M**h",
        "variant": "Default",
        "images": [
          "https://cdn.example.com/review/1.jpg"
        ],
        "likes": 42,
        "verified_purchase": true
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
    "capability": "jd.list.product_reviews",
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

### How much does the JD.com product reviews API cost?

One call costs $0.035 and returns one page of about 10 reviews. Collecting 1,000 reviews takes about 100 calls, $3.50 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.035.

### Do I need a JD.com account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from JD.com; nothing is fetched with your own JD.com account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if JD.com does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More JD.com endpoints

- [JD.com product search](https://okdata.online/apis/jd/products/search/): $0.06 per call · about 48 products per page
- [JD.com product details](https://okdata.online/apis/jd/products/get/): $0.15 per call
- [JD.com product description](https://okdata.online/apis/jd/products/description/get/): $0.06 per call
- [JD.com price](https://okdata.online/apis/jd/products/prices/get/): $0.48 per call · about 1 products per page
- [JD.com shop products](https://okdata.online/apis/jd/shops/products/list/): $0.075 per call · about 24 products per page
- [JD.com trending searches](https://okdata.online/apis/jd/trends/list/): $0.007 per call · about 14 board entries per page
- [JD.com categories](https://okdata.online/apis/jd/categories/list/): $0.007 per call · about 233 results per page
- [JD.com shop](https://okdata.online/apis/jd/shops/get/): $0.005 per call
- [JD.com product questions](https://okdata.online/apis/jd/products/questions/list/): $0.005 per call · about 10 comments per page
- [JD.com answers to a question](https://okdata.online/apis/jd/questions/answers/list/): $0.005 per call · about 10 comments per page
- [JD.com product review summary](https://okdata.online/apis/jd/products/review_summary/get/): $0.035 per call
- [JD.com search suggestions](https://okdata.online/apis/jd/suggestions/list/): $0.007 per call · about 13 board entries per page
