# 1688 product review summary API

> A 1688 offer's reviews summed up: how many there are, the average score, the positive rate, how many reviews are positive, neutral or negative, how many carry photos, and the impression tags buyers' reviews are summed up with. The totals may include reviews from Taobao; ext.includes_taobao says when they do.

Canonical page: https://okdata.online/apis/alibaba_1688/products/review_summary/get/

- **Endpoint**: `GET /v1/alibaba_1688/get/product_review_summary`
- **ID**: `alibaba_1688.get.product_review_summary`
- **Price**: $0.0035 per call
- **Returns**: one ReviewSummary object (`data.item`)
- **Status**: preview
- **Good for**: Word of mouth, Product research

## Price

One call costs $0.0035 and returns one review_summary. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The 1688 offer ID: the number in detail.1688.com/offer/<id>.html. (e.g. `1083411694147`) |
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
curl -G "https://api.okdata.online/v1/alibaba_1688/get/product_review_summary" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1083411694147'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/alibaba_1688/get/product_review_summary",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1083411694147"},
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
const url = new URL('https://api.okdata.online/v1/alibaba_1688/get/product_review_summary');
url.searchParams.set('id', "1083411694147");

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
    "capability": "alibaba_1688.get.product_review_summary",
    "id": "1083411694147"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use 1688 product review summary and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "product_id": "1083411694147",
      "url": "https://detail.1688.com/offer/1083411694147.html",
      "reviews": 4,
      "rating": 5,
      "rating_max": 5,
      "positive": 4,
      "positive_rate": 1,
      "negative": 0,
      "with_images": 4,
      "with_videos": null,
      "score_counts": null,
      "tags": {
        "性价比超高": 2
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.get.product_review_summary",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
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

### How much does the 1688 product review summary API cost?

One call costs $0.0035 and returns one review_summary. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a 1688 account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from 1688; nothing is fetched with your own 1688 account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if 1688 does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More 1688 endpoints

- [1688 product search](https://okdata.online/apis/alibaba_1688/products/search/): $0.035 per call · about 20 products per page
- [1688 product details](https://okdata.online/apis/alibaba_1688/products/get/): $0.035 per call
- [1688 product reviews](https://okdata.online/apis/alibaba_1688/products/reviews/list/): $0.035 per call · about 10 reviews per page
- [1688 supplier products](https://okdata.online/apis/alibaba_1688/shops/products/list/): $0.035 per call · about 20 products per page
- [1688 image search](https://okdata.online/apis/alibaba_1688/products/search_by_image/): $0.035 per call · about 20 products per page
- [1688 cross-border product search](https://okdata.online/apis/alibaba_1688/cross_border/products/search/): $0.035 per call · about 20 products per page
- [1688 cross-border image search](https://okdata.online/apis/alibaba_1688/cross_border/products/search_by_image/): $0.035 per call · about 20 products per page
- [1688 factory search](https://okdata.online/apis/alibaba_1688/factories/search/): $0.035 per call · about 20 results per page
- [1688 categories](https://okdata.online/apis/alibaba_1688/categories/list/): $0.035 per call · about 52 results per page
- [1688 category products](https://okdata.online/apis/alibaba_1688/categories/products/list/): $0.035 per call · about 20 products per page
- [1688 supplier profile](https://okdata.online/apis/alibaba_1688/shops/get/): $0.035 per call
- [1688 supplier categories](https://okdata.online/apis/alibaba_1688/shops/categories/list/): $0.035 per call · about 10 results per page
- [1688 shipping fee](https://okdata.online/apis/alibaba_1688/products/shipping/get/): $0.035 per call
- [1688 image upload (for image search)](https://okdata.online/apis/alibaba_1688/images/upload/): $0.035 per call
- [1688 product detail images](https://okdata.online/apis/alibaba_1688/products/detail_images/get/): $0.035 per call
- [1688 top seller rankings](https://okdata.online/apis/alibaba_1688/shops/rankings/list/): $0.06 per call · about 50 results per page
- [1688 top seller ranking categories](https://okdata.online/apis/alibaba_1688/shops/rankings/categories/list/): $0.007 per call · about 340 results per page
- [1688 dropshipping picks](https://okdata.online/apis/alibaba_1688/dropship/products/search/): $0.06 per call · about 50 products per page
- [1688 cross-border picks](https://okdata.online/apis/alibaba_1688/cross_border/products/list/): $0.028 per call · about 30 products per page
- [1688 cross-border feed](https://okdata.online/apis/alibaba_1688/cross_border/recommendations/list/): $0.06 per call · about 30 products per page
- [1688 dropshipping filters](https://okdata.online/apis/alibaba_1688/dropship/filters/list/): $0.007 per call · about 34 results per page
- [1688 dropshipping categories](https://okdata.online/apis/alibaba_1688/dropship/categories/list/): $0.007 per call · about 30 results per page
- [1688 wholesale picks](https://okdata.online/apis/alibaba_1688/wholesale/products/search/): $0.012 per call · about 50 products per page
- [1688 procurement mall categories](https://okdata.online/apis/alibaba_1688/mall/categories/list/): $0.007 per call · about 173 results per page
- [1688 procurement mall products](https://okdata.online/apis/alibaba_1688/mall/products/list/): $0.06 per call · about 20 products per page
- [1688 expert choice categories](https://okdata.online/apis/alibaba_1688/expert/categories/list/): $0.007 per call · about 1288 results per page
- [1688 expert choice](https://okdata.online/apis/alibaba_1688/expert/products/list/): $0.06 per call · about 10 products per page
- [1688 strict selection categories](https://okdata.online/apis/alibaba_1688/strict/categories/list/): $0.007 per call · about 24 results per page
- [1688 strict selection](https://okdata.online/apis/alibaba_1688/strict/products/list/): $0.06 per call · about 50 products per page
- [1688 flash sample deals](https://okdata.online/apis/alibaba_1688/samples/products/list/): $0.06 per call · about 10 products per page
- [1688 factory profile](https://okdata.online/apis/alibaba_1688/factories/get/): $0.0035 per call
- [1688 factory reviews](https://okdata.online/apis/alibaba_1688/factories/reviews/list/): $0.035 per call · about 10 reviews per page
- [1688 gold manufacturers](https://okdata.online/apis/alibaba_1688/factories/gold/list/): $0.06 per call · about 20 results per page
- [1688 gold manufacturer categories](https://okdata.online/apis/alibaba_1688/factories/gold/categories/list/): $0.007 per call · about 40 results per page
- [1688 factory rankings](https://okdata.online/apis/alibaba_1688/factories/rankings/list/): $0.06 per call · about 20 results per page
- [1688 factory ranking list](https://okdata.online/apis/alibaba_1688/factories/rankings/categories/list/): $0.007 per call · about 28 results per page
- [1688 recommended factories](https://okdata.online/apis/alibaba_1688/factories/recommended/list/): $0.06 per call · about 20 results per page
- [1688 factory filters](https://okdata.online/apis/alibaba_1688/factories/filters/list/): $0.007 per call · about 450 results per page
- [1688 similar factories](https://okdata.online/apis/alibaba_1688/factories/similar/list/): $0.06 per call · about 15 results per page
- [1688 must-buy shops](https://okdata.online/apis/alibaba_1688/shops/picks/list/): $0.06 per call · about 12 results per page
- [1688 must-buy shop categories](https://okdata.online/apis/alibaba_1688/shops/picks/categories/list/): $0.007 per call · about 2322 results per page
- [1688 custom-made categories](https://okdata.online/apis/alibaba_1688/custom/categories/list/): $0.007 per call · about 48 results per page
- [1688 custom-made goods](https://okdata.online/apis/alibaba_1688/custom/products/list/): $0.009 per call · about 20 products per page
- [1688 trending searches](https://okdata.online/apis/alibaba_1688/trends/list/): $0.007 per call · about 10 board entries per page
- [1688 search suggestions](https://okdata.online/apis/alibaba_1688/suggestions/list/): $0.012 per call · about 14 board entries per page
