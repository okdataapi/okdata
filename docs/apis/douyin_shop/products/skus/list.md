# Douyin Shop product variants API

> The variants (SKUs) of a Douyin Shop product: the options that make each (colour, size, bundle), its price and its picture. Some products answer with only some of their variants, or none; stock is not given.

Canonical page: https://okdata.online/apis/douyin_shop/products/skus/list/

- **Endpoint**: `GET /v1/douyin_shop/products/skus/list`
- **ID**: `douyin_shop.products.skus.list`
- **Price**: $0.095 per call · about 8 results per page
- **Returns**: a page of about 8 results (`data.items`, Sku objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.095 and returns one page of about 8 results. Collecting 1,000 results takes about 125 calls, $11.875 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The Douyin Shop product ID: the id= number in a haohuo.jinritemai.com link. (e.g. `3750620912119054828`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Sku](https://okdata.online/docs/objects/sku/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Variant (SKU) ID. |
| `product_id` | string | The product. |
| `name` | string | The options that make the variant. |
| `price` | number \| null | Price of the variant, in the currency given. |
| `original_price` | number \| null | Price before discount, where it differs. |
| `currency` | string | ISO 4217 currency code. |
| `image_url` | string \| null | Picture of the option. |
| `stock` | integer \| null | Units in stock, where shown. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/douyin_shop/products/skus/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=3750620912119054828'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/douyin_shop/products/skus/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "3750620912119054828"},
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
const url = new URL('https://api.okdata.online/v1/douyin_shop/products/skus/list');
url.searchParams.set('id', "3750620912119054828");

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
    "capability": "douyin_shop.products.skus.list",
    "id": "3750620912119054828"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Douyin Shop product variants and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "3615776343305986",
        "product_id": "3750620912119054828",
        "name": "颜色: 黑色",
        "price": 17.9,
        "original_price": null,
        "currency": "CNY",
        "image_url": null,
        "stock": null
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
    "capability": "douyin_shop.products.skus.list",
    "result_status": "complete",
    "billing": {
      "amount": "0.095",
      "currency": "USD",
      "balance_after": "9.905"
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

### How much does the Douyin Shop product variants API cost?

One call costs $0.095 and returns one page of about 8 results. Collecting 1,000 results takes about 125 calls, $11.875 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.095.

### Do I need a Douyin Shop account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Douyin Shop; nothing is fetched with your own Douyin Shop account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Douyin Shop does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Douyin Shop endpoints

- [Douyin Shop product search](https://okdata.online/apis/douyin_shop/products/search/): $0.095 per call · about 30 products per page
- [Douyin Shop product details](https://okdata.online/apis/douyin_shop/products/get/): $0.06 per call
- [Douyin Shop product reviews](https://okdata.online/apis/douyin_shop/products/reviews/list/): $0.06 per call · about 20 reviews per page
- [Douyin Shop store products](https://okdata.online/apis/douyin_shop/shops/products/list/): $0.075 per call · about 10 products per page
