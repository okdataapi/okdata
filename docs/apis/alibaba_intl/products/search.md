# Alibaba.com product search API

> Search Alibaba.com's wholesale products by English keyword, 48 a page: title, price range and quantity tiers, minimum order, units sold, stars, images, category and certificates, and the supplier with its country, years on Alibaba.com, rating, half-year orders and badges. Filter by price, minimum order, supplier country, rating and verification, certificates, local stock, delivery time, samples and promotions; sort by relevance or by 180-day sales.

Canonical page: https://okdata.online/apis/alibaba_intl/products/search/

- **Endpoint**: `GET /v1/alibaba_intl/search/products`
- **ID**: `alibaba_intl.search.products`
- **Price**: $0.005 per call · about 48 products per page
- **Returns**: a page of about 48 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.005 and returns one page of about 48 products. Collecting 1,000 products takes about 21 calls, $0.105 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Product words in English. (e.g. `yoga mat`) |
| `category_id` | string | no |  | Only this category: an Alibaba.com category ID (digits). (e.g. `201218604`) |
| `price_min` | string | no |  | Lowest price in USD. (e.g. `2`) |
| `price_max` | string | no |  | Highest price in USD. (e.g. `20`) |
| `min_order_min` | integer | no |  | Only products whose minimum order is at least this many units. (e.g. `100`) |
| `min_order_max` | integer | no |  | Only products whose minimum order is at most this many units, such as 10 for small batches. (e.g. `10`) |
| `country` | string | no |  | Only suppliers in this country. A two-letter code, such as US, DE or IN. (e.g. `CN`) |
| `rating_min` | string: 4 / 4.5 / 5 | no |  | Only suppliers rated at least this, out of 5. |
| `verified` | boolean | no | `false` | Only Verified suppliers (factory inspected). |
| `guaranteed` | boolean | no | `false` | Only products with the on-time dispatch guarantee. |
| `local_stock` | string | no |  | Only products with local stock in this country. A two-letter code, such as US, DE or IN. (e.g. `US`) |
| `delivery_days_max` | string: 18 / 24 / 30 | no |  | Only products that can arrive within this many days. |
| `product_certification` | string | no |  | Only products with this certificate, such as CE, FCC, RoHS or UKCA. (e.g. `CE`) |
| `management_certification` | string | no |  | Only suppliers holding this management certificate, such as ISO, BSCI, SEDEX or FSC. (e.g. `ISO`) |
| `samples` | boolean | no | `false` | Only products that offer samples. |
| `on_sale` | boolean | no | `false` | Only products on promotion; their price, discount and sale dates come in ext. |
| `sort` | string: relevance / popular | no | `relevance` | relevance (the default) or popular (sales in the last 180 days, highest first). |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Product](https://okdata.online/docs/objects/product/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Product ID in the shop. |
| `url` | string | Product page. |
| `title` | string | Product title. |
| `price` | number \| null | Current price (the lowest variant), in the currency given. |
| `original_price` | number \| null | List price before discount, where shown. |
| `currency` | string \| null | ISO 4217 currency code. |
| `sold` | integer \| null | Units sold, as the shop shows it. |
| `rating` | number \| null | Average stars, 0 to 5. |
| `reviews` | integer \| null | Number of reviews. |
| `images` | string[] \| null | Product image URLs. |
| `shop` | ShopRef | Who sells it. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/alibaba_intl/search/products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=yoga mat'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/alibaba_intl/search/products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "yoga mat"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["price"], row["currency"], row["sold"], row["title"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/alibaba_intl/search/products');
url.searchParams.set('query', "yoga mat");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.price, row.currency, row.sold, row.title.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "alibaba_intl.search.products",
    "query": "yoga mat"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Alibaba.com product search and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1600688273687",
        "url": "https://www.alibaba.com/product-detail/Home-Exercise-Custom-Logo-Gym-Fitness_1600688273687.html",
        "title": "Custom Logo Eco TPE Pilates Yoga Mat",
        "price": 3.8,
        "original_price": null,
        "currency": "USD",
        "sold": null,
        "rating": 5,
        "reviews": null,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "cnshengde",
          "name": "Fuqing Shengde Plastic & Rubber Products Co., Ltd.",
          "url": "https://cnshengde.en.alibaba.com/"
        }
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
    "capability": "alibaba_intl.search.products",
    "result_status": "complete",
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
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

### How much does the Alibaba.com product search API cost?

One call costs $0.005 and returns one page of about 48 products. Collecting 1,000 products takes about 21 calls, $0.105 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.005.

### Do I need a Alibaba.com account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Alibaba.com; nothing is fetched with your own Alibaba.com account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Alibaba.com does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Alibaba.com endpoints

- [Alibaba.com buying requests (RFQs)](https://okdata.online/apis/alibaba_intl/buying_requests/list/): $0.06 per call · about 20 posts per page
- [Alibaba.com buying request details](https://okdata.online/apis/alibaba_intl/buying_requests/get/): $0.0025 per call
- [Alibaba.com related products](https://okdata.online/apis/alibaba_intl/products/related/): $0.06 per call · about 100 products per page
- [Alibaba.com customizable products](https://okdata.online/apis/alibaba_intl/products/customizable/list/): $0.06 per call · about 120 products per page
- [Alibaba.com search by image](https://okdata.online/apis/alibaba_intl/products/search_by_image/): $0.007 per call · about 20 products per page
- [Alibaba.com shipping estimate](https://okdata.online/apis/alibaba_intl/products/shipping/get/): $0.035 per call
- [Alibaba.com supplier search](https://okdata.online/apis/alibaba_intl/suppliers/search/): $0.035 per call · about 20 results per page
- [Alibaba.com top suppliers in a category](https://okdata.online/apis/alibaba_intl/suppliers/top/list/): $0.06 per call · about 20 results per page
- [Alibaba.com supplier reviews](https://okdata.online/apis/alibaba_intl/suppliers/reviews/list/): $0.045 per call · about 20 reviews per page
- [Alibaba.com supplier profile](https://okdata.online/apis/alibaba_intl/suppliers/get/): $0.0025 per call
- [Alibaba.com supplier products](https://okdata.online/apis/alibaba_intl/suppliers/products/list/): $0.028 per call · about 16 products per page
- [Alibaba.com product details](https://okdata.online/apis/alibaba_intl/products/get/): $0.0025 per call
- [Alibaba.com product reviews](https://okdata.online/apis/alibaba_intl/products/reviews/list/): $0.016 per call · about 20 reviews per page
- [Alibaba.com categories](https://okdata.online/apis/alibaba_intl/categories/list/): $0.007 per call · about 50 results per page
- [Alibaba.com products in a category](https://okdata.online/apis/alibaba_intl/categories/products/list/): $0.06 per call · about 48 products per page
- [Alibaba.com search suggestions](https://okdata.online/apis/alibaba_intl/keywords/related/): $0.007 per call · about 10 results per page
- [Alibaba.com trending searches](https://okdata.online/apis/alibaba_intl/trends/list/): $0.007 per call · about 18 board entries per page
