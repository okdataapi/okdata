# Coupang Korea popular and price-drop products API

> What sells on Coupang Korea right now (one page), products whose price just dropped, or products below their usual price, about 32 a page: product ID, title, link, picture, price in won and star rating; ext has the rank, the item and seller-listing IDs, the discount in percent, whether the price is at its all-time low and whether it is almost sold out. The number of reviews is there for some.

Canonical page: https://okdata.online/apis/coupang/products/popular/list/

- **Endpoint**: `GET /v1/coupang/list/popular_products`
- **ID**: `coupang.list.popular_products`
- **Price**: $0.06 per call · about 32 products per page
- **Returns**: a page of about 32 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Trend research

## Price

One call costs $0.06 and returns one page of about 32 products. Collecting 1,000 products takes about 32 calls, $1.92 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `list` | string: popular / price_drops / below_usual | no | `popular` | Which list: popular (the default, one page), price_drops (the price just fell) or below_usual (below its usual price). |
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
curl "https://api.okdata.online/v1/coupang/list/popular_products" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/coupang/list/popular_products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/coupang/list/popular_products');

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
    "capability": "coupang.list.popular_products"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Coupang Korea popular and price-drop products and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "687884264652839",
        "url": "https://www.tw.coupang.com/products/687884264652839?itemId=491825643028488&vendorItemId=491825643044870",
        "title": "Type-C 60W PD 編織快充線 2m 灰白色",
        "price": 110,
        "original_price": null,
        "currency": "TWD",
        "sold": null,
        "rating": null,
        "reviews": null,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": null,
          "name": null,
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
    "capability": "coupang.list.popular_products",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### How much does the Coupang Korea popular and price-drop products API cost?

One call costs $0.06 and returns one page of about 32 products. Collecting 1,000 products takes about 32 calls, $1.92 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a Coupang account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Coupang; nothing is fetched with your own Coupang account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Coupang does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Coupang endpoints

- [Coupang Korea category products](https://okdata.online/apis/coupang/categories/products/list/): $0.06 per call · about 32 products per page
- [Coupang Korea product and price history](https://okdata.online/apis/coupang/products/get/): $0.005 per call
- [Coupang Taiwan product search](https://okdata.online/apis/coupang/products/search/): $0.06 per call · about 25 products per page
- [Coupang Korea product search](https://okdata.online/apis/coupang/products/search_korea/): $0.0035 per call · about 60 products per page
- [Coupang Taiwan best sellers](https://okdata.online/apis/coupang/bestsellers/list/): $0.06 per call · about 30 products per page
