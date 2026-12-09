# 1688 supplier categories API

> How a 1688 supplier sorts its offers: its own categories and sub-categories, with the number of offers in each.

Canonical page: https://okdata.online/apis/alibaba_1688/shops/categories/list/

- **Endpoint**: `GET /v1/alibaba_1688/shops/categories/list`
- **ID**: `alibaba_1688.shops.categories.list`
- **Price**: $0.029 per call · about 10 results per page
- **Returns**: a page of about 10 results (`data.items`, ProductCategory objects)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.029 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $2.90 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The supplier's member ID, starting b2b-: the shop.id in search results or product details. (e.g. `b2b-2222843280068b7e78`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [ProductCategory](https://okdata.online/docs/objects/product_category/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Category ID; give it to the endpoints that list a category. |
| `name` | string | Category name. |
| `name_en` | string \| null | English name, where given. |
| `parent_id` | string \| null | The parent category; null at the top. |
| `level` | integer \| null | Depth in the tree, 1 for the top. |
| `has_children` | boolean \| null | Whether it has sub-categories. |
| `products` | integer \| null | Products in it, where the shop counts them. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/alibaba_1688/shops/categories/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=b2b-2222843280068b7e78'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/alibaba_1688/shops/categories/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "b2b-2222843280068b7e78"},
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
const url = new URL('https://api.okdata.online/v1/alibaba_1688/shops/categories/list');
url.searchParams.set('id', "b2b-2222843280068b7e78");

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
    "capability": "alibaba_1688.shops.categories.list",
    "id": "b2b-2222843280068b7e78"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use 1688 supplier categories and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "54",
        "name": "服饰配件、饰品",
        "name_en": "Apparel Accessories & Jewelry",
        "parent_id": null,
        "level": 1,
        "has_children": true,
        "products": 15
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
    "capability": "alibaba_1688.shops.categories.list",
    "result_status": "complete",
    "billing": {
      "amount": "0.029",
      "currency": "USD",
      "balance_after": "9.971"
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

### How much does the 1688 supplier categories API cost?

One call costs $0.029 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $2.90 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.029.

### Do I need a 1688 account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from 1688; nothing is fetched with your own 1688 account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if 1688 does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More 1688 endpoints

- [1688 product search](https://okdata.online/apis/alibaba_1688/products/search/): $0.029 per call · about 20 products per page
- [1688 product details](https://okdata.online/apis/alibaba_1688/products/get/): $0.029 per call
- [1688 product reviews](https://okdata.online/apis/alibaba_1688/products/reviews/list/): $0.029 per call · about 10 reviews per page
- [1688 supplier products](https://okdata.online/apis/alibaba_1688/shops/products/list/): $0.029 per call · about 20 products per page
- [1688 image search](https://okdata.online/apis/alibaba_1688/products/search_by_image/): $0.029 per call · about 20 products per page
- [1688 cross-border product search](https://okdata.online/apis/alibaba_1688/cross_border/products/search/): $0.029 per call · about 20 products per page
- [1688 cross-border image search](https://okdata.online/apis/alibaba_1688/cross_border/products/search_by_image/): $0.029 per call · about 20 products per page
- [1688 factory search](https://okdata.online/apis/alibaba_1688/factories/search/): $0.029 per call · about 20 results per page
- [1688 categories](https://okdata.online/apis/alibaba_1688/categories/list/): $0.029 per call · about 52 results per page
- [1688 category products](https://okdata.online/apis/alibaba_1688/categories/products/list/): $0.029 per call · about 20 products per page
- [1688 supplier profile](https://okdata.online/apis/alibaba_1688/shops/get/): $0.029 per call
- [1688 shipping fee](https://okdata.online/apis/alibaba_1688/products/shipping/get/): $0.029 per call
- [1688 product detail images](https://okdata.online/apis/alibaba_1688/products/detail_images/get/): $0.029 per call
