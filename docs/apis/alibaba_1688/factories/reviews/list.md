# 1688 factory reviews API

> The reviews one 1688 factory received across its products, 10 a page: stars, text, photos, the variant bought, the date and the ID of the product reviewed (product_id, for alibaba_1688.products.get). No buyer details.

Canonical page: https://okdata.online/apis/alibaba_1688/factories/reviews/list/

- **Endpoint**: `GET /v1/alibaba_1688/list/factory_reviews`
- **ID**: `alibaba_1688.list.factory_reviews`
- **Price**: $0.035 per call · about 10 reviews per page
- **Returns**: a page of about 10 reviews (`data.items`, Review objects)
- **Status**: preview
- **Good for**: Word of mouth, Product research

## Price

One call costs $0.035 and returns one page of about 10 reviews. Collecting 1,000 reviews takes about 100 calls, $3.50 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The factory's member ID, mostly starting b2b-: the id of a factory or shop row, or shop.id on 1688 products. (e.g. `b2b-2204524020`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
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
curl -G "https://api.okdata.online/v1/alibaba_1688/list/factory_reviews" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=b2b-2204524020'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/alibaba_1688/list/factory_reviews",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "b2b-2204524020"},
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
const url = new URL('https://api.okdata.online/v1/alibaba_1688/list/factory_reviews');
url.searchParams.set('id', "b2b-2204524020");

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
    "capability": "alibaba_1688.list.factory_reviews",
    "id": "b2b-2204524020"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use 1688 factory reviews, read the first two pages and sum up what buyers like and what they complain about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "41113904141",
        "product_id": "1083411694147",
        "rating": 5,
        "text": "能调节粗细，手冲或者法压都能适配，转动起来很顺滑。",
        "translation": "Great grinder, the espresso comes out much better.",
        "published_at": "2026-10-13T11:40:02Z",
        "author_name": "t**2",
        "variant": "规格:手摇咖啡研磨器（黑色）",
        "images": [
          "https://cdn.example.com/review/1.jpg"
        ],
        "likes": 42,
        "verified_purchase": null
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
    "capability": "alibaba_1688.list.factory_reviews",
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

### How much does the 1688 factory reviews API cost?

One call costs $0.035 and returns one page of about 10 reviews. Collecting 1,000 reviews takes about 100 calls, $3.50 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.035.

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
- [1688 gold manufacturers](https://okdata.online/apis/alibaba_1688/factories/gold/list/): $0.06 per call · about 20 results per page
- [1688 gold manufacturer categories](https://okdata.online/apis/alibaba_1688/factories/gold/categories/list/): $0.007 per call · about 40 results per page
- [1688 factory rankings](https://okdata.online/apis/alibaba_1688/factories/rankings/list/): $0.06 per call · about 20 results per page
- [1688 factory ranking list](https://okdata.online/apis/alibaba_1688/factories/rankings/categories/list/): $0.007 per call · about 28 results per page
- [1688 recommended factories](https://okdata.online/apis/alibaba_1688/factories/recommended/list/): $0.06 per call · about 20 results per page
- [1688 factory filters](https://okdata.online/apis/alibaba_1688/factories/filters/list/): $0.007 per call · about 450 results per page
- [1688 similar factories](https://okdata.online/apis/alibaba_1688/factories/similar/list/): $0.06 per call · about 15 results per page
- [1688 must-buy shops](https://okdata.online/apis/alibaba_1688/shops/picks/list/): $0.06 per call · about 12 results per page
- [1688 must-buy shop categories](https://okdata.online/apis/alibaba_1688/shops/picks/categories/list/): $0.007 per call · about 2322 results per page
- [1688 product review summary](https://okdata.online/apis/alibaba_1688/products/review_summary/get/): $0.0035 per call
- [1688 custom-made categories](https://okdata.online/apis/alibaba_1688/custom/categories/list/): $0.007 per call · about 48 results per page
- [1688 custom-made goods](https://okdata.online/apis/alibaba_1688/custom/products/list/): $0.009 per call · about 20 products per page
- [1688 trending searches](https://okdata.online/apis/alibaba_1688/trends/list/): $0.007 per call · about 10 board entries per page
- [1688 search suggestions](https://okdata.online/apis/alibaba_1688/suggestions/list/): $0.012 per call · about 14 board entries per page
