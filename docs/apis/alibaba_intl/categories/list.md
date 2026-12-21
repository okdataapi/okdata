# Alibaba.com categories API

> Alibaba.com's category tree, one level per call: the 40-odd top-level categories, or with category_id the next level down. Each with its ID, name, parent, level and whether it is a leaf; a leaf category has a top-supplier ranking.

Canonical page: https://okdata.online/apis/alibaba_intl/categories/list/

- **Endpoint**: `GET /v1/alibaba_intl/list/categories`
- **ID**: `alibaba_intl.list.categories`
- **Price**: $0.007 per call · about 50 results per page
- **Returns**: a page of about 50 results (`data.items`, ProductCategory objects)
- **Status**: preview
- **Good for**: Product research

## Price

One call costs $0.007 and returns one page of about 50 results. Collecting 1,000 results takes about 20 calls, $0.14 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `category_id` | string | no |  | The category whose subcategories you want: an Alibaba.com category ID (digits). Top-level categories when left out. (e.g. `36`) |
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
curl "https://api.okdata.online/v1/alibaba_intl/list/categories" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/alibaba_intl/list/categories",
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
const url = new URL('https://api.okdata.online/v1/alibaba_intl/list/categories');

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
    "capability": "alibaba_intl.list.categories"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Alibaba.com categories and sum up what comes back.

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
    "capability": "alibaba_intl.list.categories",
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

### How much does the Alibaba.com categories API cost?

One call costs $0.007 and returns one page of about 50 results. Collecting 1,000 results takes about 20 calls, $0.14 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.007.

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
- [Alibaba.com product search](https://okdata.online/apis/alibaba_intl/products/search/): $0.005 per call · about 48 products per page
- [Alibaba.com product details](https://okdata.online/apis/alibaba_intl/products/get/): $0.0025 per call
- [Alibaba.com product reviews](https://okdata.online/apis/alibaba_intl/products/reviews/list/): $0.016 per call · about 20 reviews per page
- [Alibaba.com products in a category](https://okdata.online/apis/alibaba_intl/categories/products/list/): $0.06 per call · about 48 products per page
- [Alibaba.com search suggestions](https://okdata.online/apis/alibaba_intl/keywords/related/): $0.007 per call · about 10 results per page
- [Alibaba.com trending searches](https://okdata.online/apis/alibaba_intl/trends/list/): $0.007 per call · about 18 board entries per page
