# Shopee official shops (Shopee Mall) API

> The directory of official shops (Shopee Mall) in one Shopee store, up to 100 a page in Shopee's order (by brand initial; a short page is not the last): the shop's ID and link, its Shopee username (name) and, in ext, the brand names it is listed under (a shop with several brands is one row) and how many official shops the store has (ext.total_shops). For a shop's rating, followers and products, pass its ID with the same country to shopee.shops.get or shopee.shops.products.list.

Canonical page: https://okdata.online/apis/shopee/shops/official/list/

- **Endpoint**: `GET /v1/shopee/list/official_shops`
- **ID**: `shopee.list.official_shops`
- **Price**: $0.06 per call · about 100 results per page
- **Returns**: a page of about 100 results (`data.items`, Shop objects)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.06 and returns one page of about 100 results. Collecting 1,000 results takes about 10 calls, $0.60 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `country` | string: sg / id / tw / th / my / ph / vn / br / mx | no | `sg` | The Shopee store: sg (Singapore, the default), id, tw, th, my, ph, vn, br or mx. |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Shop](https://okdata.online/docs/objects/shop/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Shop or supplier ID: the seller ID on Taobao, the member ID (b2b-…) on 1688. |
| `url` | string \| null | Shop page. |
| `name` | string | Shop or company name. |
| `logo_url` | string \| null | Shop logo. |
| `location` | string \| null | Where it is, as the marketplace shows it. |
| `followers` | integer \| null | People who follow or saved the shop. |
| `ratings` | object \| null | The marketplace's ratings for the shop, by the name it shows, as numbers (5.0, 4.7). |
| `tags` | string[] \| null | Labels the marketplace puts on the shop: factory, flagship, years on the platform, services. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/shopee/list/official_shops" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/shopee/list/official_shops",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/shopee/list/official_shops');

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
    "capability": "shopee.list.official_shops"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Shopee official shops (Shopee Mall) and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "b2b-2222843280068b7e78",
        "url": "https://shop425752538.taobao.com",
        "name": "徐州朗安玻璃制品有限公司",
        "logo_url": null,
        "location": "江苏 铜山县",
        "followers": 67063,
        "ratings": {
          "综合体验": 4.7
        },
        "tags": [
          "源头工厂"
        ]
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
    "capability": "shopee.list.official_shops",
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

### How much does the Shopee official shops (Shopee Mall) API cost?

One call costs $0.06 and returns one page of about 100 results. Collecting 1,000 results takes about 10 calls, $0.60 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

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
- [Shopee review counts by variant](https://okdata.online/apis/shopee/products/reviews/variants/list/): $0.075 per call · about 200 results per page
- [Shopee shop categories](https://okdata.online/apis/shopee/shops/categories/list/): $0.075 per call · about 50 results per page
- [Shopee search suggestions](https://okdata.online/apis/shopee/suggestions/list/): $0.0025 per call · about 10 board entries per page
- [Shopee flash sale](https://okdata.online/apis/shopee/flash_sales/list/): $0.035 per call · about 16 products per page
