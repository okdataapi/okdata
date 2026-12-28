# Taobao shop profile API

> A Taobao or Tmall shop by seller ID and shop ID: name, logo, followers, its ratings (overall, description, service, logistics), badges such as years open, number of products, its categories, hot search words and whether it is live now.

Canonical page: https://okdata.online/apis/taobao/shops/get/

- **Endpoint**: `GET /v1/taobao/shops/get`
- **ID**: `taobao.shops.get`
- **Price**: $0.095 per call
- **Returns**: one Shop object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.095 and returns one shop. 1,000 lookups cost $95.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The seller ID (also called user ID): shop.id in a product's details or in search results. (e.g. `4219453987`) |
| `shop_id` | string | yes |  | The shop ID: ext.shop_id in a product's details, or the number in a shop<id>.taobao.com link. (e.g. `425752538`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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
curl -G "https://api.okdata.online/v1/taobao/shops/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=4219453987' \
  --data-urlencode 'shop_id=425752538'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/taobao/shops/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "4219453987", "shop_id": "425752538"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/taobao/shops/get');
url.searchParams.set('id', "4219453987");
url.searchParams.set('shop_id', "425752538");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "taobao.shops.get",
    "id": "4219453987",
    "shop_id": "425752538"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Taobao shop profile and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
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
  },
  "warnings": [],
  "meta": {
    "capability": "taobao.shops.get",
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

### How much does the Taobao shop profile API cost?

One call costs $0.095 and returns one shop. 1,000 lookups cost $95.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Taobao & Tmall account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Taobao & Tmall; nothing is fetched with your own Taobao & Tmall account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Taobao & Tmall does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Taobao & Tmall endpoints

- [Taobao product search](https://okdata.online/apis/taobao/products/search/): $0.075 per call · about 10 products per page
- [Taobao product details](https://okdata.online/apis/taobao/products/get/): $0.06 per call
- [Taobao product reviews](https://okdata.online/apis/taobao/products/reviews/list/): $0.075 per call · about 20 reviews per page
- [Taobao shop products](https://okdata.online/apis/taobao/shops/products/list/): $0.075 per call · about 60 products per page
- [Taobao product Q&A](https://okdata.online/apis/taobao/products/questions/list/): $0.06 per call · about 10 results per page
- [Taobao product detail images](https://okdata.online/apis/taobao/products/detail_images/get/): $0.035 per call
- [Taobao product sales](https://okdata.online/apis/taobao/products/sales/get/): $0.06 per call
- [Taobao trending searches](https://okdata.online/apis/taobao/trends/list/): $0.007 per call · about 10 board entries per page
- [Taobao category products](https://okdata.online/apis/taobao/categories/products/list/): $0.045 per call · about 20 products per page
