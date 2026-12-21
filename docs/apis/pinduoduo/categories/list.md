# Pinduoduo category tree API

> Pinduoduo's product category tree in tree order, about 590 rows in one answer, or one top-level category's branch: ID, name, level (1 top-level, 2 group, 3 category) and parent; ext has the top-level category it sits under, the picture and the link. The weekly picks group (999999) sits under every top-level category and a category can be in several groups, so tell rows apart by parent and ext.root_id; 推荐 (999998) and 品牌 (999997) at the top are entry points rather than categories. Any ID here goes to pinduoduo.list.category_products.

Canonical page: https://okdata.online/apis/pinduoduo/categories/list/

- **Endpoint**: `GET /v1/pinduoduo/list/categories`
- **ID**: `pinduoduo.list.categories`
- **Price**: $0.007 per call · about 588 results per page
- **Returns**: a page of about 588 results (`data.items`, ProductCategory objects)
- **Status**: preview
- **Good for**: Product research

## Price

One call costs $0.007 and returns one page of about 588 results. Collecting 1,000 results takes about 2 calls, $0.014 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `category_id` | string | no |  | Optional: one top-level category, the ID of a level 1 row (9975 is food); the whole tree when left out. (e.g. `9975`) |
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
curl "https://api.okdata.online/v1/pinduoduo/list/categories" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/pinduoduo/list/categories",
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
const url = new URL('https://api.okdata.online/v1/pinduoduo/list/categories');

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
    "capability": "pinduoduo.list.categories"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Pinduoduo category tree and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "15",
        "name": "百货",
        "name_en": null,
        "parent_id": null,
        "level": 1,
        "has_children": true,
        "products": null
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
    "capability": "pinduoduo.list.categories",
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

### How much does the Pinduoduo category tree API cost?

One call costs $0.007 and returns one page of about 588 results. Collecting 1,000 results takes about 2 calls, $0.014 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.007.

### Do I need a Pinduoduo (拼多多) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Pinduoduo (拼多多); nothing is fetched with your own Pinduoduo (拼多多) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Pinduoduo (拼多多) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Pinduoduo (拼多多) endpoints

- [Pinduoduo Ten Billion Subsidy products](https://okdata.online/apis/pinduoduo/subsidy/products/list/): $0.06 per call · about 20 products per page
- [Pinduoduo subsidy check](https://okdata.online/apis/pinduoduo/subsidy/checks/list/): $0.012 per call · about 2 products per page
- [Pinduoduo flash sale products](https://okdata.online/apis/pinduoduo/flash_sales/products/list/): $0.06 per call · about 18 products per page
- [Pinduoduo channel sections](https://okdata.online/apis/pinduoduo/channels/list/): $0.007 per call · about 320 results per page
- [Pinduoduo channel section products](https://okdata.online/apis/pinduoduo/channels/products/list/): $0.06 per call · about 20 products per page
- [Pinduoduo live rooms](https://okdata.online/apis/pinduoduo/live/rooms/list/): $0.06 per call · about 16 results per page
- [Pinduoduo selection categories](https://okdata.online/apis/pinduoduo/categories/selection/list/): $0.007 per call · about 218 results per page
- [Pinduoduo product search](https://okdata.online/apis/pinduoduo/products/search/): $0.012 per call · about 20 products per page
- [Pinduoduo search suggestions](https://okdata.online/apis/pinduoduo/keywords/related/): $0.007 per call · about 20 results per page
- [Pinduoduo trending searches](https://okdata.online/apis/pinduoduo/trends/list/): $0.007 per call · about 20 board entries per page
- [Pinduoduo category products](https://okdata.online/apis/pinduoduo/categories/products/list/): $0.012 per call · about 20 products per page
- [Pinduoduo home feed](https://okdata.online/apis/pinduoduo/home/products/list/): $0.022 per call · about 20 products per page
- [Pinduoduo product reviews](https://okdata.online/apis/pinduoduo/products/reviews/list/): $0.035 per call · about 10 reviews per page
- [Pinduoduo shop details](https://okdata.online/apis/pinduoduo/shops/get/): $0.012 per call
- [Pinduoduo shop products](https://okdata.online/apis/pinduoduo/shops/products/list/): $0.012 per call · about 20 products per page
