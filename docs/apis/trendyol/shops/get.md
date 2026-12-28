# Trendyol store profile API

> One Trendyol store: name, logo, its score out of 10 (ratings.rating), products on the Turkish store and abroad, whether it is verified, the ranking Trendyol gives it (such as a category's best sellers) and when it opened. Its products are in trendyol.list.shop_products.

Canonical page: https://okdata.online/apis/trendyol/shops/get/

- **Endpoint**: `GET /v1/trendyol/get/shop`
- **ID**: `trendyol.get.shop`
- **Price**: $0.009 per call
- **Returns**: one Shop object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.009 and returns one shop. 1,000 lookups cost $9.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `shop` | string | yes |  | The store's number (shop.id on Trendyol product rows), or a store link with -m-<number> or mid=<number> in it. (e.g. `968`) |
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
curl -G "https://api.okdata.online/v1/trendyol/get/shop" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'shop=968'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/trendyol/get/shop",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"shop": "968"},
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
const url = new URL('https://api.okdata.online/v1/trendyol/get/shop');
url.searchParams.set('shop', "968");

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
    "capability": "trendyol.get.shop",
    "shop": "968"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Trendyol store profile and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "968",
      "url": "https://www.trendyol.com/sr?mid=968",
      "name": "Trendyol",
      "logo_url": null,
      "location": null,
      "followers": null,
      "ratings": {
        "rating": 9.7
      },
      "tags": [
        "Verified"
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "trendyol.get.shop",
    "result_status": "complete",
    "billing": {
      "amount": "0.009",
      "currency": "USD",
      "balance_after": "9.991"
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

### How much does the Trendyol store profile API cost?

One call costs $0.009 and returns one shop. 1,000 lookups cost $9.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Trendyol account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Trendyol; nothing is fetched with your own Trendyol account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Trendyol does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Trendyol endpoints

- [Trendyol product search](https://okdata.online/apis/trendyol/products/search/): $0.022 per call · about 36 products per page
- [Trendyol product details](https://okdata.online/apis/trendyol/products/get/): $0.0025 per call
- [Trendyol sellers of a product](https://okdata.online/apis/trendyol/products/offers/list/): $0.0025 per call · about 30 products per page
- [Trendyol product reviews](https://okdata.online/apis/trendyol/products/reviews/list/): $0.022 per call · about 30 reviews per page
- [Trendyol search filters](https://okdata.online/apis/trendyol/filters/list/): $0.007 per call · about 200 results per page
- [Trendyol store products](https://okdata.online/apis/trendyol/shops/products/list/): $0.022 per call · about 36 products per page
- [Trendyol category and brand products](https://okdata.online/apis/trendyol/categories/products/list/): $0.022 per call · about 36 products per page
- [Trendyol trending searches](https://okdata.online/apis/trendyol/keywords/trending/): $0.007 per call · about 10 board entries per page
- [Trendyol bought together](https://okdata.online/apis/trendyol/products/bought_together/list/): $0.009 per call · about 20 products per page
- [Trendyol category top 100](https://okdata.online/apis/trendyol/categories/rankings/list/): $0.009 per call · about 20 products per page
- [Reviews of a Trendyol store's products](https://okdata.online/apis/trendyol/shops/product_reviews/list/): $0.007 per call · about 20 reviews per page
- [Trendyol categories](https://okdata.online/apis/trendyol/categories/list/): $0.007 per call · about 19 results per page
- [Trendyol daily price history](https://okdata.online/apis/trendyol/products/prices/history/): $0.035 per call
- [Trendyol product questions](https://okdata.online/apis/trendyol/products/questions/list/): $0.012 per call · about 20 results per page
- [Trendyol similar products](https://okdata.online/apis/trendyol/products/related/): $0.009 per call · about 20 products per page
- [Trendyol store service ratings](https://okdata.online/apis/trendyol/shops/reviews/list/): $0.007 per call · about 20 reviews per page
