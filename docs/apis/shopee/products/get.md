# Shopee product details API

> One Shopee product by its link: title, price and currency, rating and number of ratings, the main picture, and the shop's name and link; ext has the description. Shopee hides some figures from visitors, so a product can come without its price or rating. No units sold or variants.

Canonical page: https://okdata.online/apis/shopee/products/get/

- **Endpoint**: `GET /v1/shopee/products/get`
- **ID**: `shopee.products.get`
- **Price**: $0.0035 per call
- **Returns**: one Product object (`data.item`)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.0035 and returns one product. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The Shopee product link, with the shop ID and item ID in it (i.<shop>.<item> or /product/<shop>/<item>). (e.g. `https://shopee.co.id/product/1033236584/27556328487`) |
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
curl -G "https://api.okdata.online/v1/shopee/products/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://shopee.co.id/product/1033236584/27556328487'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/shopee/products/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://shopee.co.id/product/1033236584/27556328487"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["price"], row["currency"], row["sold"], row["title"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/shopee/products/get');
url.searchParams.set('url', "https://shopee.co.id/product/1033236584/27556328487");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.price, row.currency, row.sold, row.title.slice(0, 60));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "shopee.products.get",
    "url": "https://shopee.co.id/product/1033236584/27556328487"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Shopee product details and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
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
  },
  "warnings": [],
  "meta": {
    "capability": "shopee.products.get",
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

### How much does the Shopee product details API cost?

One call costs $0.0035 and returns one product. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Shopee account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Shopee; nothing is fetched with your own Shopee account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Shopee does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Shopee endpoints

- [Shopee product search](https://okdata.online/apis/shopee/products/search/): $0.016 per call · about 20 products per page
- [Shopee product reviews](https://okdata.online/apis/shopee/products/reviews/list/): $0.035 per call · about 20 reviews per page
- [Shopee shop profile](https://okdata.online/apis/shopee/shops/get/): $0.0025 per call
- [Shopee shop products](https://okdata.online/apis/shopee/shops/products/list/): $0.0035 per call · about 20 products per page
- [Shopee trending searches](https://okdata.online/apis/shopee/trends/list/): $0.0025 per call · about 35 board entries per page
- [Shopee review counts by variant](https://okdata.online/apis/shopee/products/reviews/variants/list/): $0.075 per call · about 200 results per page
- [Shopee shop categories](https://okdata.online/apis/shopee/shops/categories/list/): $0.075 per call · about 50 results per page
- [Shopee search suggestions](https://okdata.online/apis/shopee/suggestions/list/): $0.0025 per call · about 10 board entries per page
- [Shopee flash sale](https://okdata.online/apis/shopee/flash_sales/list/): $0.035 per call · about 16 products per page
- [Shopee official shops (Shopee Mall)](https://okdata.online/apis/shopee/shops/official/list/): $0.06 per call · about 100 results per page
