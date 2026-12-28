# Tokopedia related products API

> The products Tokopedia recommends under one product, 12 in one answer: more from the same store (the default) or similar products, mostly from other stores (type similar). Each has title, price and original price in rupiah, discount, the first photo, star rating, number of reviews, units sold as Tokopedia words it and the store's ID and link; the store's name and city come with similar only.

Canonical page: https://okdata.online/apis/tokopedia/products/related/

- **Endpoint**: `GET /v1/tokopedia/related/products`
- **ID**: `tokopedia.related.products`
- **Price**: $0.007 per call · about 12 products per page
- **Returns**: a page of about 12 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.007 and returns one page of about 12 products. Collecting 1,000 products takes about 84 calls, $0.588 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The product's number: the id on tokopedia.search.products, tokopedia.list.shop_products and tokopedia.get.product answers. (e.g. `100520424370`) |
| `type` | string: same_shop / similar | no | `same_shop` | same_shop: more from the same store (the default); similar: the same kind of product, mostly from other stores. |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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
curl -G "https://api.okdata.online/v1/tokopedia/related/products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=100520424370'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/tokopedia/related/products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "100520424370"},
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
const url = new URL('https://api.okdata.online/v1/tokopedia/related/products');
url.searchParams.set('id', "100520424370");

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
    "capability": "tokopedia.related.products",
    "id": "100520424370"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Tokopedia related products and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "100520424370",
        "url": "https://www.tokopedia.com/ky-fast-indonesia/ky-x55-earphone-tidur-suara-stereo-level-hifi-tahan-air-ipx5-1731477216369411872",
        "title": "KY X55 Earphone Tidur Suara Stereo Level HiFi, Tahan Air iPX5",
        "price": 51048,
        "original_price": 139000,
        "currency": "IDR",
        "sold": 736270,
        "rating": 4.7,
        "reviews": 100842,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "7496156860489960224",
          "name": "KY FAST INDONESIA",
          "url": "https://www.tokopedia.com/ky-fast-indonesia"
        }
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
    "capability": "tokopedia.related.products",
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

### How much does the Tokopedia related products API cost?

One call costs $0.007 and returns one page of about 12 products. Collecting 1,000 products takes about 84 calls, $0.588 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.007.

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
- [Tokopedia product rating breakdown](https://okdata.online/apis/tokopedia/products/review_summary/get/): $0.007 per call
- [Tokopedia store profile](https://okdata.online/apis/tokopedia/shops/get/): $0.0035 per call
- [Tokopedia store products](https://okdata.online/apis/tokopedia/shops/products/list/): $0.022 per call · about 20 products per page
- [Tokopedia store ratings](https://okdata.online/apis/tokopedia/shops/ratings/get/): $0.0035 per call
- [Tokopedia store shelves](https://okdata.online/apis/tokopedia/shops/showcases/list/): $0.007 per call · about 40 results per page
- [Tokopedia categories](https://okdata.online/apis/tokopedia/categories/list/): $0.007 per call · about 30 results per page
- [Tokopedia today's deals](https://okdata.online/apis/tokopedia/deals/list/): $0.012 per call · about 20 products per page
- [Tokopedia category products](https://okdata.online/apis/tokopedia/categories/products/list/): $0.012 per call · about 20 products per page
- [Tokopedia product variants](https://okdata.online/apis/tokopedia/products/skus/list/): $0.0025 per call · about 10 results per page
- [Reviews of a Tokopedia store's products](https://okdata.online/apis/tokopedia/shops/reviews/list/): $0.009 per call · about 20 reviews per page
- [Tokopedia store search](https://okdata.online/apis/tokopedia/shops/search/): $0.005 per call · about 10 results per page
- [Tokopedia search suggestions](https://okdata.online/apis/tokopedia/suggestions/list/): $0.007 per call · about 10 board entries per page
