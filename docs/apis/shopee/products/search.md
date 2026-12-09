# Shopee product search API

> Search a Shopee market by keyword, as shoppers see it in Southeast Asia, Taiwan or Latin America: title, price and original price, units sold, rating, photo and shop. By relevance, sales, newest or price.

Canonical page: https://okdata.online/apis/shopee/products/search/

- **Endpoint**: `GET /v1/shopee/products/search`
- **ID**: `shopee.products.search`
- **Price**: $0.013 per call · about 20 products per page
- **Returns**: a page of about 20 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.013 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $0.65 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `phone case`) |
| `country` | string: id / tw / th / my / sg / ph / vn / br / mx / co / cl | no | `id` | The Shopee market: id (Indonesia, the default), tw, th, my, sg, ph, vn, br, mx, co or cl. Prices come in that market's currency. |
| `sort` | string: relevance / popular / newest / price_asc / price_desc | no | `relevance` | Relevance (the default), best selling, newest, or price low to high or high to low. |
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
curl -G "https://api.okdata.online/v1/shopee/products/search" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=phone case'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/shopee/products/search",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "phone case"},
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
const url = new URL('https://api.okdata.online/v1/shopee/products/search');
url.searchParams.set('query', "phone case");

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
    "capability": "shopee.products.search",
    "query": "phone case"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Shopee product search and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "27556328487",
        "url": "https://shopee.co.id/product/1033236584/27556328487",
        "title": "Casing HP Silikon Anti Crack",
        "price": 15000,
        "original_price": 25000,
        "currency": "IDR",
        "sold": 1200,
        "rating": 4.9,
        "reviews": 312,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "1033236584",
          "name": "Gadget Corner ID",
          "url": "https://shopee.co.id/shop/1033236584"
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
    "capability": "shopee.products.search",
    "result_status": "complete",
    "billing": {
      "amount": "0.013",
      "currency": "USD",
      "balance_after": "9.987"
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

### How much does the Shopee product search API cost?

One call costs $0.013 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $0.65 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.013.

### Do I need a Shopee account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Shopee; nothing is fetched with your own Shopee account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Shopee does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Shopee endpoints

- [Shopee product details](https://okdata.online/apis/shopee/products/get/): $0.003 per call
- [Shopee product reviews](https://okdata.online/apis/shopee/products/reviews/list/): $0.027 per call · about 20 reviews per page
- [Shopee shop profile](https://okdata.online/apis/shopee/shops/get/): $0.0012 per call
- [Shopee shop products](https://okdata.online/apis/shopee/shops/products/list/): $0.003 per call · about 20 products per page
- [Shopee trending searches](https://okdata.online/apis/shopee/trends/list/): $0.0012 per call · about 35 board entries per page
