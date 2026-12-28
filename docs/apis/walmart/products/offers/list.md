# Walmart product offers API

> Every seller's offer on one Walmart.com product, in one call: price and currency, the condition in Walmart's own words as its page shows them (ext.condition; seen so far: 'New', 'Open Box'), whether it is in stock (ext.in_stock) and the note Walmart shows with it, such as free 90-day returns (ext.note). id is the seller ID; ext.seller_name and ext.seller_url are the seller and its Walmart seller page, when Walmart shows them. Find products with walmart.products.search.

Canonical page: https://okdata.online/apis/walmart/products/offers/list/

- **Endpoint**: `GET /v1/walmart/list/product_offers`
- **ID**: `walmart.list.product_offers`
- **Price**: $0.12 per call · about 10 results per page
- **Returns**: a page of about 10 results (`data.items`, Sku objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.12 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $12.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The product's Walmart.com link (…/ip/<id>). (e.g. `https://www.walmart.com/ip/20665210020`) |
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
curl -G "https://api.okdata.online/v1/walmart/list/product_offers" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.walmart.com/ip/20665210020'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/walmart/list/product_offers",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.walmart.com/ip/20665210020"},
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
const url = new URL('https://api.okdata.online/v1/walmart/list/product_offers');
url.searchParams.set('url', "https://www.walmart.com/ip/20665210020");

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
    "capability": "walmart.list.product_offers",
    "url": "https://www.walmart.com/ip/20665210020"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Walmart product offers and sum up what comes back.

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
    "capability": "walmart.list.product_offers",
    "result_status": "complete",
    "billing": {
      "amount": "0.12",
      "currency": "USD",
      "balance_after": "9.88"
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

### How much does the Walmart product offers API cost?

One call costs $0.12 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $12.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.12.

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
- [Walmart search suggestions](https://okdata.online/apis/walmart/suggestions/list/): $0.0025 per call · about 10 board entries per page
- [Walmart product review summary](https://okdata.online/apis/walmart/products/review_summary/get/): $0.0035 per call
- [Walmart seller profile](https://okdata.online/apis/walmart/sellers/get/): $0.005 per call
- [Walmart seller products](https://okdata.online/apis/walmart/sellers/products/list/): $0.0035 per call · about 40 products per page
