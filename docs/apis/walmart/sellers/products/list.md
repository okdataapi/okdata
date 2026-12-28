# Walmart seller products API

> The products a third-party seller sells on walmart.com, about 40 a page and up to 25 pages: title, price and earlier price, star rating, number of reviews, whether it is in stock, the seller and the photos; ext has whether it is a sponsored slot. Sort by relevance, popularity, rating, price or newest. A short page is not the end. US store sellers.

Canonical page: https://okdata.online/apis/walmart/sellers/products/list/

- **Endpoint**: `GET /v1/walmart/list/seller_products`
- **ID**: `walmart.list.seller_products`
- **Price**: $0.0035 per call · about 40 products per page
- **Returns**: a page of about 40 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Product research

## Price

One call costs $0.0035 and returns one page of about 40 products. Collecting 1,000 products takes about 25 calls, $0.0875 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The seller ID: the number in a walmart.com/seller/<id> link (shop.id of a Walmart product), or that link. (e.g. `103206265`) |
| `sort` | string: relevance / popular / top_rated / price_asc / price_desc / newest | no | `relevance` | Order: relevance (the default), popular, top_rated, price_asc, price_desc or newest. |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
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
curl -G "https://api.okdata.online/v1/walmart/list/seller_products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=103206265'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/walmart/list/seller_products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "103206265"},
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
const url = new URL('https://api.okdata.online/v1/walmart/list/seller_products');
url.searchParams.set('id', "103206265");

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
    "capability": "walmart.list.seller_products",
    "id": "103206265"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Walmart seller products and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "20665210020",
        "url": "https://www.walmart.com/ip/20665210020",
        "title": "Midea AutoSense 7 Qt. Air Fryer",
        "price": 89.99,
        "original_price": null,
        "currency": "USD",
        "sold": null,
        "rating": 4.9,
        "reviews": 32,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": null,
          "name": "Midea America Corp.",
          "url": null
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
    "capability": "walmart.list.seller_products",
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

### How much does the Walmart seller products API cost?

One call costs $0.0035 and returns one page of about 40 products. Collecting 1,000 products takes about 25 calls, $0.0875 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Walmart account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Walmart; nothing is fetched with your own Walmart account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Walmart does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Walmart endpoints

- [Walmart product search](https://okdata.online/apis/walmart/products/search/): $0.0035 per call · about 20 products per page
- [Walmart product details](https://okdata.online/apis/walmart/products/get/): $0.0035 per call
- [Walmart categories](https://okdata.online/apis/walmart/categories/list/): $0.0025 per call · about 40 results per page
- [Walmart category products](https://okdata.online/apis/walmart/categories/products/list/): $0.0035 per call · about 40 products per page
- [Walmart best sellers](https://okdata.online/apis/walmart/products/bestsellers/list/): $0.0035 per call · about 40 products per page
- [Walmart product offers](https://okdata.online/apis/walmart/products/offers/list/): $0.12 per call · about 10 results per page
- [Walmart search suggestions](https://okdata.online/apis/walmart/suggestions/list/): $0.0025 per call · about 10 board entries per page
- [Walmart product review summary](https://okdata.online/apis/walmart/products/review_summary/get/): $0.0035 per call
- [Walmart seller profile](https://okdata.online/apis/walmart/sellers/get/): $0.005 per call
