# Alibaba.com shipping estimate API

> What shipping one Alibaba.com product to a country costs: the fee for the quantity asked (the minimum order when left out), each way it can go with its fee and transit days, where it ships from, the lead time and whether import taxes are included.

Canonical page: https://okdata.online/apis/alibaba_intl/products/shipping/get/

- **Endpoint**: `GET /v1/alibaba_intl/get/product_shipping`
- **ID**: `alibaba_intl.get.product_shipping`
- **Price**: $0.035 per call
- **Returns**: one ShippingQuote object (`data.item`)
- **Status**: preview
- **Good for**: Product research

## Price

One call costs $0.035 and returns one shipping_quote. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The product ID (digits): the number at the end of an alibaba.com/product-detail/ link. Give id or url. (e.g. `1601725735477`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://www.alibaba.com/product-detail/Phone-Case_1601725735477.html`) |
| `country` | string | yes |  | Where it ships to: a two-letter country code, such as US, DE or GB. (e.g. `DE`) |
| `quantity` | integer | no |  | How many units, in the product's unit; the minimum order when left out. (e.g. `100`) |
| `ship_from` | string | no |  | The warehouse country, for products stocked in several countries; CN by default. A two-letter code, such as US, DE or IN. (e.g. `CN`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [ShippingQuote](https://okdata.online/docs/objects/shipping_quote/).

| Field | Type | Description |
|---|---|---|
| `product_id` | string | The product. |
| `destination` | string | Where it ships to, as shown. |
| `unit` | string \| null | What the fee is counted by: kg or piece. |
| `first_units` | number \| null | How much the first fee covers, in unit. |
| `first_fee` | number \| null | The first fee, in the currency given. |
| `next_units` | number \| null | Each further step, in unit. |
| `next_fee` | number \| null | The fee for each further step. |
| `quantity` | integer \| null | Items the quote is for. |
| `weight_kg` | number \| null | Weight the quote is for, in kg, where given. |
| `total_fee` | number \| null | The fee for that quantity or weight; null where the marketplace does not work it out (use the steps above). |
| `currency` | string | ISO 4217 currency code. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/alibaba_intl/get/product_shipping" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1601725735477' \
  --data-urlencode 'country=DE'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/alibaba_intl/get/product_shipping",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1601725735477", "country": "DE"},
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
const url = new URL('https://api.okdata.online/v1/alibaba_intl/get/product_shipping');
url.searchParams.set('id', "1601725735477");
url.searchParams.set('country', "DE");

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
    "capability": "alibaba_intl.get.product_shipping",
    "id": "1601725735477",
    "country": "DE"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Alibaba.com shipping estimate and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "product_id": "1601725735477",
      "destination": "DE",
      "unit": "pieces",
      "first_units": 1,
      "first_fee": 6,
      "next_units": 1,
      "next_fee": 2,
      "quantity": 10,
      "weight_kg": null,
      "total_fee": 0.52,
      "currency": "USD"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_intl.get.product_shipping",
    "result_status": "complete",
    "billing": {
      "amount": "0.035",
      "currency": "USD",
      "balance_after": "9.965"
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

### How much does the Alibaba.com shipping estimate API cost?

One call costs $0.035 and returns one shipping_quote. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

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
- [Alibaba.com supplier search](https://okdata.online/apis/alibaba_intl/suppliers/search/): $0.035 per call · about 20 results per page
- [Alibaba.com top suppliers in a category](https://okdata.online/apis/alibaba_intl/suppliers/top/list/): $0.06 per call · about 20 results per page
- [Alibaba.com supplier reviews](https://okdata.online/apis/alibaba_intl/suppliers/reviews/list/): $0.045 per call · about 20 reviews per page
- [Alibaba.com supplier profile](https://okdata.online/apis/alibaba_intl/suppliers/get/): $0.0025 per call
- [Alibaba.com supplier products](https://okdata.online/apis/alibaba_intl/suppliers/products/list/): $0.028 per call · about 16 products per page
- [Alibaba.com product search](https://okdata.online/apis/alibaba_intl/products/search/): $0.005 per call · about 48 products per page
- [Alibaba.com product details](https://okdata.online/apis/alibaba_intl/products/get/): $0.0025 per call
- [Alibaba.com product reviews](https://okdata.online/apis/alibaba_intl/products/reviews/list/): $0.016 per call · about 20 reviews per page
- [Alibaba.com categories](https://okdata.online/apis/alibaba_intl/categories/list/): $0.007 per call · about 50 results per page
- [Alibaba.com products in a category](https://okdata.online/apis/alibaba_intl/categories/products/list/): $0.06 per call · about 48 products per page
- [Alibaba.com search suggestions](https://okdata.online/apis/alibaba_intl/keywords/related/): $0.007 per call · about 10 results per page
- [Alibaba.com trending searches](https://okdata.online/apis/alibaba_intl/trends/list/): $0.007 per call · about 18 board entries per page
