# Shopee review counts by variant API

> How a Shopee product's reviews spread over its variants, as Shopee counts them for its review filter: one row for each option (ext.variant: {"顏色": "黑色"}, in the shop's own words) and, where the product has two option groups, one for each pair of options too; reviews is the count and ext.image_url the option's picture. Shopee's counts need not add up to the product's review total. Shopee Taiwan, Indonesia and Thailand only.

Canonical page: https://okdata.online/apis/shopee/products/reviews/variants/list/

- **Endpoint**: `GET /v1/shopee/list/review_counts_by_variant`
- **ID**: `shopee.list.review_counts_by_variant`
- **Price**: $0.075 per call · about 200 results per page
- **Returns**: a page of about 200 results (`data.items`, ReviewSummary objects)
- **Status**: preview
- **Good for**: Product research, Word of mouth

## Price

One call costs $0.075 and returns one page of about 200 results. Collecting 1,000 results takes about 5 calls, $0.375 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The product link on shopee.tw, shopee.co.id or shopee.co.th, with the shop ID and item ID in it (i.<shop>.<item> or /product/<shop>/<item>). (e.g. `https://shopee.tw/product/1491451549/43752189301`) |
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
curl -G "https://api.okdata.online/v1/shopee/list/review_counts_by_variant" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://shopee.tw/product/1491451549/43752189301'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/shopee/list/review_counts_by_variant",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://shopee.tw/product/1491451549/43752189301"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/shopee/list/review_counts_by_variant');
url.searchParams.set('url', "https://shopee.tw/product/1491451549/43752189301");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "shopee.list.review_counts_by_variant",
    "url": "https://shopee.tw/product/1491451549/43752189301"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Shopee review counts by variant and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "product_id": "43752189301",
        "url": "https://shopee.tw/product/1491451549/43752189301",
        "reviews": 303,
        "rating": null,
        "rating_max": null,
        "positive": null,
        "positive_rate": null,
        "negative": null,
        "with_images": null,
        "with_videos": null,
        "score_counts": null,
        "tags": null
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
    "capability": "shopee.list.review_counts_by_variant",
    "result_status": "complete",
    "billing": {
      "amount": "0.075",
      "currency": "USD",
      "balance_after": "9.925"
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

### How much does the Shopee review counts by variant API cost?

One call costs $0.075 and returns one page of about 200 results. Collecting 1,000 results takes about 5 calls, $0.375 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.075.

### Do I need a Shopee account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Shopee; nothing is fetched with your own Shopee account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Shopee does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Shopee endpoints

- [Shopee product search](https://okdata.online/apis/shopee/products/search/): $0.016 per call · about 20 products per page
- [Shopee product details](https://okdata.online/apis/shopee/products/get/): $0.0035 per call
- [Shopee product reviews](https://okdata.online/apis/shopee/products/reviews/list/): $0.035 per call · about 20 reviews per page
- [Shopee shop profile](https://okdata.online/apis/shopee/shops/get/): $0.0025 per call
- [Shopee shop products](https://okdata.online/apis/shopee/shops/products/list/): $0.0035 per call · about 20 products per page
- [Shopee trending searches](https://okdata.online/apis/shopee/trends/list/): $0.0025 per call · about 35 board entries per page
- [Shopee shop categories](https://okdata.online/apis/shopee/shops/categories/list/): $0.075 per call · about 50 results per page
- [Shopee search suggestions](https://okdata.online/apis/shopee/suggestions/list/): $0.0025 per call · about 10 board entries per page
- [Shopee flash sale](https://okdata.online/apis/shopee/flash_sales/list/): $0.035 per call · about 16 products per page
- [Shopee official shops (Shopee Mall)](https://okdata.online/apis/shopee/shops/official/list/): $0.06 per call · about 100 results per page
