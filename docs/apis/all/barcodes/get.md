# Product by barcode API

> What a product barcode stands for in China's barcode register: the product's name, brand, spec (such as 250毫升), category, the company that registered the barcode with its address and registration status, and size and weight where on file. A barcode that is not on file is not found.

Canonical page: https://okdata.online/apis/all/barcodes/get/

- **Endpoint**: `GET /v1/all/get/barcode_product`
- **ID**: `all.get.barcode_product`
- **Price**: $0.007 per call
- **Returns**: one BarcodeProduct object (`data.item`)
- **Status**: preview
- **Good for**: Product research

## Price

One call costs $0.007 and returns one barcode_product. 1,000 lookups cost $7.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The barcode: 8 to 14 digits (EAN-13, EAN-8, GTIN-14). (e.g. `6920202888883`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [BarcodeProduct](https://okdata.online/docs/objects/barcode_product/).

| Field | Type | Description |
|---|---|---|
| `barcode` | string | The barcode asked for (EAN-13 and the like). |
| `name` | string \| null | The product name, as registered. |
| `brand` | string \| null | The brand. |
| `spec` | string \| null | The spec, such as the net content (250毫升). |
| `category` | string \| null | The product category, in Chinese, where registered. |
| `manufacturer` | string \| null | The company that registered the barcode, a business. |
| `manufacturer_address` | string \| null | That company's address, where registered. |
| `registration_status` | string \| null | Whether the registration is valid, in Chinese (有效). |
| `gross_weight` | string \| null | Gross weight as registered, with its unit. |
| `width` | string \| null | Width as registered, with its unit. |
| `height` | string \| null | Height as registered, with its unit. |
| `depth` | string \| null | Depth as registered, with its unit. |
| `image_url` | string \| null | A picture of the product, where one can be shared. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/all/get/barcode_product" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=6920202888883'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/all/get/barcode_product",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "6920202888883"},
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
const url = new URL('https://api.okdata.online/v1/all/get/barcode_product');
url.searchParams.set('id', "6920202888883");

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
    "capability": "all.get.barcode_product",
    "id": "6920202888883"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Product by barcode and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "barcode": "6920202888883",
      "name": "红牛维生素功能饮料",
      "brand": "红牛",
      "spec": "250毫升",
      "category": null,
      "manufacturer": "红牛维他命饮料有限公司",
      "manufacturer_address": "北京市怀柔区雁栖工业开发区88号",
      "registration_status": "有效",
      "gross_weight": null,
      "width": null,
      "height": null,
      "depth": null,
      "image_url": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "all.get.barcode_product",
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

### How much does the Product by barcode API cost?

One call costs $0.007 and returns one barcode_product. 1,000 lookups cost $7.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a All platforms account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from All platforms; nothing is fetched with your own All platforms account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if All platforms does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More All platforms endpoints

- [Banned-word check for Chinese post copy](https://okdata.online/apis/all/texts/check/): $0.028 per call
- [All hot lists in one call](https://okdata.online/apis/all/trends/list/): $0.035 per call · about 400 board entries per page
- [Weather now in a Chinese city](https://okdata.online/apis/all/weather/get/): $0.0025 per call
- [7-day weather forecast for a Chinese city](https://okdata.online/apis/all/weather/forecast/): $0.0025 per call · about 7 results per page
- [Hourly weather for a Chinese city](https://okdata.online/apis/all/weather/hourly/): $0.0025 per call · about 25 results per page
- [Shanghai Gold Exchange prices](https://okdata.online/apis/all/gold/prices/): $0.0025 per call · about 11 results per page
- [Crude oil price: WTI or Brent](https://okdata.online/apis/all/crude_oil/get/): $0.0025 per call
- [A Chinese bank's exchange rates](https://okdata.online/apis/all/exchange_rates/list/): $0.0025 per call · about 50 results per page
- [Plate-number traffic restrictions in a Chinese city](https://okdata.online/apis/all/traffic_restrictions/list/): $0.007 per call · about 10 results per page
- [Search posts across Chinese platforms](https://okdata.online/apis/all/posts/search/): $0.06 per call · about 10 posts per page
