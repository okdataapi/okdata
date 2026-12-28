# Walmart categories API

> One level of Walmart.com's US category tree: each category's ID, name, parent and level. Leave id out for the top level; give a category's id for the level below it. The IDs go to walmart.categories.products.list and walmart.products.bestsellers.list.

Canonical page: https://okdata.online/apis/walmart/categories/list/

- **Endpoint**: `GET /v1/walmart/categories/list`
- **ID**: `walmart.categories.list`
- **Price**: $0.0025 per call · about 40 results per page
- **Returns**: a page of about 40 results (`data.items`, ProductCategory objects)
- **Status**: preview
- **Good for**: Product research

## Price

One call costs $0.0025 and returns one page of about 40 results. Collecting 1,000 results takes about 25 calls, $0.0625 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | A category ID to list the level below it. Leave out for the top level. (e.g. `3944`) |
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
curl -G "https://api.okdata.online/v1/walmart/categories/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=3944'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/walmart/categories/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "3944"},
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
const url = new URL('https://api.okdata.online/v1/walmart/categories/list');
url.searchParams.set('id', "3944");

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
    "capability": "walmart.categories.list",
    "id": "3944"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Walmart categories and sum up what comes back.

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
    "capability": "walmart.categories.list",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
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

### How much does the Walmart categories API cost?

One call costs $0.0025 and returns one page of about 40 results. Collecting 1,000 results takes about 25 calls, $0.0625 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a Walmart account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Walmart; nothing is fetched with your own Walmart account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Walmart does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Walmart endpoints

- [Walmart product search](https://okdata.online/apis/walmart/products/search/): $0.0035 per call · about 20 products per page
- [Walmart product details](https://okdata.online/apis/walmart/products/get/): $0.0035 per call
- [Walmart category products](https://okdata.online/apis/walmart/categories/products/list/): $0.0035 per call · about 40 products per page
- [Walmart best sellers](https://okdata.online/apis/walmart/products/bestsellers/list/): $0.0035 per call · about 40 products per page
- [Walmart product offers](https://okdata.online/apis/walmart/products/offers/list/): $0.12 per call · about 10 results per page
- [Walmart search suggestions](https://okdata.online/apis/walmart/suggestions/list/): $0.0025 per call · about 10 board entries per page
- [Walmart product review summary](https://okdata.online/apis/walmart/products/review_summary/get/): $0.0035 per call
- [Walmart seller profile](https://okdata.online/apis/walmart/sellers/get/): $0.005 per call
- [Walmart seller products](https://okdata.online/apis/walmart/sellers/products/list/): $0.0035 per call · about 40 products per page
