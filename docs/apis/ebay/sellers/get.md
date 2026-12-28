# eBay seller profile API

> An eBay seller's public profile by user name: store name and link, logo, country, followers, the share of positive feedback and the detailed seller ratings (ratings), Top Rated status, and in ext the feedback score, items sold, member since and the positive, neutral and negative feedback of the last 1, 6 and 12 months.

Canonical page: https://okdata.online/apis/ebay/sellers/get/

- **Endpoint**: `GET /v1/ebay/get/seller`
- **ID**: `ebay.get.seller`
- **Price**: $0.0025 per call
- **Returns**: one Shop object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring, Product research

## Price

One call costs $0.0025 and returns one shop. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `seller` | string | yes |  | The seller's eBay user name (not the store's display name). (e.g. `musicmagpie`) |
| `domain` | string: ebay.com / ebay.co.uk / ebay.de / ebay.fr / ebay.it / ebay.es / ebay.com.au / ebay.ca | no | `ebay.com` | Which eBay site: ebay.com (the default), ebay.co.uk, ebay.de, ebay.fr, ebay.it, ebay.es, ebay.com.au or ebay.ca. |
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
curl -G "https://api.okdata.online/v1/ebay/get/seller" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'seller=musicmagpie'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/ebay/get/seller",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"seller": "musicmagpie"},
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
const url = new URL('https://api.okdata.online/v1/ebay/get/seller');
url.searchParams.set('seller', "musicmagpie");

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
    "capability": "ebay.get.seller",
    "seller": "musicmagpie"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use eBay seller profile and sum up what comes back.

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
    "capability": "ebay.get.seller",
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

### How much does the eBay seller profile API cost?

One call costs $0.0025 and returns one shop. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a eBay account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from eBay; nothing is fetched with your own eBay account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if eBay does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More eBay endpoints

- [eBay listing search](https://okdata.online/apis/ebay/products/search/): $0.0035 per call · about 20 products per page
- [eBay listing details](https://okdata.online/apis/ebay/products/get/): $0.0025 per call
- [eBay sold listings](https://okdata.online/apis/ebay/products/sold/list/): $0.0035 per call · about 20 products per page
- [An eBay seller's sold items](https://okdata.online/apis/ebay/sellers/sold/list/): $0.005 per call · about 100 products per page
- [eBay search suggestions](https://okdata.online/apis/ebay/suggestions/list/): $0.007 per call · about 10 board entries per page
- [eBay seller feedback](https://okdata.online/apis/ebay/sellers/reviews/list/): $0.0025 per call · about 25 reviews per page
