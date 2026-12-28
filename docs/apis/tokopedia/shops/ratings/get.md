# Tokopedia store ratings API

> One Tokopedia store's ratings: the average out of 5 (ratings.rating), how many ratings in all and how many with text or photos, and the count for each star (ext.score_counts). A store nobody has rated has no average. Its profile is in tokopedia.get.shop.

Canonical page: https://okdata.online/apis/tokopedia/shops/ratings/get/

- **Endpoint**: `GET /v1/tokopedia/get/shop_ratings`
- **ID**: `tokopedia.get.shop_ratings`
- **Price**: $0.0035 per call
- **Returns**: one Shop object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring, Word of mouth

## Price

One call costs $0.0035 and returns one shop. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `shop` | string | yes |  | The store: its name as in its link (tokopedia.com/<name>), the link itself, or the store's number. (e.g. `xiaomi`) |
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
curl -G "https://api.okdata.online/v1/tokopedia/get/shop_ratings" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'shop=xiaomi'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/tokopedia/get/shop_ratings",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"shop": "xiaomi"},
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
const url = new URL('https://api.okdata.online/v1/tokopedia/get/shop_ratings');
url.searchParams.set('shop', "xiaomi");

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
    "capability": "tokopedia.get.shop_ratings",
    "shop": "xiaomi"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Tokopedia store ratings and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "7496156860489960224",
      "url": "https://www.tokopedia.com/ky-fast-indonesia",
      "name": "KY FAST INDONESIA",
      "logo_url": null,
      "location": "Kab. Tangerang",
      "followers": 368,
      "ratings": null,
      "tags": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "tokopedia.get.shop_ratings",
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

### How much does the Tokopedia store ratings API cost?

One call costs $0.0035 and returns one shop. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Tokopedia account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Tokopedia; nothing is fetched with your own Tokopedia account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Tokopedia does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Tokopedia endpoints

- [Tokopedia product search](https://okdata.online/apis/tokopedia/products/search/): $0.022 per call · about 20 products per page
- [Tokopedia product details](https://okdata.online/apis/tokopedia/products/get/): $0.0025 per call
- [Tokopedia product reviews](https://okdata.online/apis/tokopedia/products/reviews/list/): $0.012 per call · about 20 reviews per page
- [Tokopedia product rating breakdown](https://okdata.online/apis/tokopedia/products/review_summary/get/): $0.007 per call
- [Tokopedia store profile](https://okdata.online/apis/tokopedia/shops/get/): $0.0035 per call
- [Tokopedia store products](https://okdata.online/apis/tokopedia/shops/products/list/): $0.022 per call · about 20 products per page
- [Tokopedia store shelves](https://okdata.online/apis/tokopedia/shops/showcases/list/): $0.007 per call · about 40 results per page
- [Tokopedia categories](https://okdata.online/apis/tokopedia/categories/list/): $0.007 per call · about 30 results per page
- [Tokopedia today's deals](https://okdata.online/apis/tokopedia/deals/list/): $0.012 per call · about 20 products per page
- [Tokopedia category products](https://okdata.online/apis/tokopedia/categories/products/list/): $0.012 per call · about 20 products per page
- [Tokopedia related products](https://okdata.online/apis/tokopedia/products/related/): $0.007 per call · about 12 products per page
- [Tokopedia product variants](https://okdata.online/apis/tokopedia/products/skus/list/): $0.0025 per call · about 10 results per page
- [Reviews of a Tokopedia store's products](https://okdata.online/apis/tokopedia/shops/reviews/list/): $0.009 per call · about 20 reviews per page
- [Tokopedia store search](https://okdata.online/apis/tokopedia/shops/search/): $0.005 per call · about 10 results per page
- [Tokopedia search suggestions](https://okdata.online/apis/tokopedia/suggestions/list/): $0.007 per call · about 10 board entries per page
