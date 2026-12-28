# Tokopedia product rating breakdown API

> One Tokopedia product's ratings summed up: the average out of 5, how many ratings, how many reviews carry photos, the count for each star, and the topics Tokopedia sums reviews up with (quality, packaging, delivery…), each with how many reviews mention it (tags) and its own score (ext.topic_scores).

Canonical page: https://okdata.online/apis/tokopedia/products/review_summary/get/

- **Endpoint**: `GET /v1/tokopedia/get/product_review_summary`
- **ID**: `tokopedia.get.product_review_summary`
- **Price**: $0.007 per call
- **Returns**: one ReviewSummary object (`data.item`)
- **Status**: preview
- **Good for**: Word of mouth, Product research

## Price

One call costs $0.007 and returns one review_summary. 1,000 lookups cost $7.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The product's number: the id on tokopedia.search.products, tokopedia.list.shop_products and tokopedia.get.product answers. (e.g. `100520424370`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [ReviewSummary](https://okdata.online/docs/objects/review_summary/).

| Field | Type | Description |
|---|---|---|
| `product_id` | string | The product: the offer ID on 1688, the SKU ID on JD.com, the product ID on Xiaohongshu. |
| `url` | string \| null | The product page. |
| `reviews` | integer \| null | Reviews in all, as the marketplace counts them. Where it only gives a rounded figure (JD.com writes 200万+), the figure without the plus: at least that many. |
| `rating` | number \| null | The average score, out of rating_max. |
| `rating_max` | number \| null | The top score. |
| `positive` | integer \| null | Reviews the marketplace counts as positive. |
| `positive_rate` | number \| null | The share of reviews that are positive, from 0 to 1, as the marketplace works it out. |
| `negative` | integer \| null | Reviews the marketplace counts as negative. |
| `with_images` | integer \| null | Reviews with photos. |
| `with_videos` | integer \| null | Reviews with videos. |
| `score_counts` | object \| null | Reviews by score, from 1 to rating_max, where the marketplace gives them. |
| `tags` | object \| null | The tags the marketplace sums reviews up with, and how many reviews carry each. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/tokopedia/get/product_review_summary" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=100520424370'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/tokopedia/get/product_review_summary",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "100520424370"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/tokopedia/get/product_review_summary');
url.searchParams.set('id', "100520424370");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "tokopedia.get.product_review_summary",
    "id": "100520424370"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Tokopedia product rating breakdown and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "product_id": "100520424370",
      "url": null,
      "reviews": 100842,
      "rating": 4.7,
      "rating_max": 5,
      "positive": null,
      "positive_rate": null,
      "negative": null,
      "with_images": 18788,
      "with_videos": null,
      "score_counts": {
        "1": 1789,
        "2": 966,
        "3": 2830,
        "4": 10871,
        "5": 84386
      },
      "tags": {
        "Kualitas Barang": 37001,
        "Pengiriman": 3500
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "tokopedia.get.product_review_summary",
    "result_status": "complete",
    "billing": {
      "amount": "0.007",
      "currency": "USD",
      "balance_after": "9.993"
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

### How much does the Tokopedia product rating breakdown API cost?

One call costs $0.007 and returns one review_summary. 1,000 lookups cost $7.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Tokopedia account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Tokopedia; nothing is fetched with your own Tokopedia account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Tokopedia does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Tokopedia endpoints

- [Tokopedia product search](https://okdata.online/apis/tokopedia/products/search/): $0.022 per call · about 20 products per page
- [Tokopedia product details](https://okdata.online/apis/tokopedia/products/get/): $0.0025 per call
- [Tokopedia product reviews](https://okdata.online/apis/tokopedia/products/reviews/list/): $0.012 per call · about 20 reviews per page
- [Tokopedia store profile](https://okdata.online/apis/tokopedia/shops/get/): $0.0035 per call
- [Tokopedia store products](https://okdata.online/apis/tokopedia/shops/products/list/): $0.022 per call · about 20 products per page
- [Tokopedia store ratings](https://okdata.online/apis/tokopedia/shops/ratings/get/): $0.0035 per call
- [Tokopedia store shelves](https://okdata.online/apis/tokopedia/shops/showcases/list/): $0.007 per call · about 40 results per page
- [Tokopedia categories](https://okdata.online/apis/tokopedia/categories/list/): $0.007 per call · about 30 results per page
- [Tokopedia today's deals](https://okdata.online/apis/tokopedia/deals/list/): $0.012 per call · about 20 products per page
- [Tokopedia category products](https://okdata.online/apis/tokopedia/categories/products/list/): $0.012 per call · about 20 products per page
- [Tokopedia related products](https://okdata.online/apis/tokopedia/products/related/): $0.007 per call · about 12 products per page
- [Tokopedia product variants](https://okdata.online/apis/tokopedia/products/skus/list/): $0.0025 per call · about 10 results per page
- [Reviews of a Tokopedia store's products](https://okdata.online/apis/tokopedia/shops/reviews/list/): $0.009 per call · about 20 reviews per page
- [Tokopedia store search](https://okdata.online/apis/tokopedia/shops/search/): $0.005 per call · about 10 results per page
- [Tokopedia search suggestions](https://okdata.online/apis/tokopedia/suggestions/list/): $0.007 per call · about 10 board entries per page
