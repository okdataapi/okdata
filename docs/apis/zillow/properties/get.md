# Zillow home details API

> One home on Zillow by its page link: the Zestimate and rent Zestimate, the tax assessed value and tax rate (ext.property_tax_rate), the last sale price and date, beds, baths, interior and lot area, year built, home type and days on Zillow. No agent names or contact details and no map position.

Canonical page: https://okdata.online/apis/zillow/properties/get/

- **Endpoint**: `GET /v1/zillow/get/property`
- **ID**: `zillow.get.property`
- **Price**: $0.0035 per call
- **Returns**: one Property object (`data.item`)
- **Status**: preview
- **Good for**: Product research

## Price

One call costs $0.0035 and returns one property. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The home's page on Zillow (zillow.com/homedetails/…_zpid/), as zillow.search.properties gives it. (e.g. `https://www.zillow.com/homedetails/18-Zelma-Dr-Greenville-SC-29617/11026045_zpid/`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Property](https://okdata.online/docs/objects/property/).

| Field | Type | Description |
|---|---|---|
| `id` | string | The home's id on the site: Realtor.com's property id, Zillow's zpid. |
| `url` | string \| null | The home's page on the site. |
| `address` | string \| null | Street address, with the unit where there is one. |
| `city` | string \| null | City. |
| `state` | string \| null | Two-letter US state code. |
| `postal_code` | string \| null | ZIP code. |
| `status` | string \| null | for_sale, sold, for_rent…, as the site puts it, in lowercase. |
| `price` | number \| null | The price the site shows: the asking price, or the sale price once sold. |
| `currency` | string \| null | ISO 4217 currency code of the prices. |
| `type` | string \| null | single_family, condos, townhomes…, as the site puts it, in lowercase. |
| `beds` | number \| null | Bedrooms. |
| `baths` | number \| null | Bathrooms. |
| `area_sqft` | number \| null | Interior area in square feet. |
| `lot_sqft` | number \| null | Lot area in square feet. |
| `year_built` | integer \| null | Year built. |
| `listed_at` | string \| null | When it was listed, ISO 8601 in UTC, where given. |
| `sold_at` | string \| null | When it last sold, ISO 8601 in UTC, where given. |
| `sold_price` | number \| null | The price it last sold for, where given. |
| `estimate` | number \| null | The site's estimate of the home's value (Zillow's Zestimate), where given. |
| `rent_estimate` | number \| null | The site's estimate of the monthly rent, where given. |
| `tax_assessed_value` | number \| null | The value assessed for property tax, where given. |
| `days_on_market` | integer \| null | Days on the site, as the site counts them. |
| `broker` | string \| null | The listing brokerage, a business, where given; never an agent. |
| `image_url` | string \| null | A photo of the home, where given. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/zillow/get/property" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.zillow.com/homedetails/18-Zelma-Dr-Greenville-SC-29617/11026045_zpid/'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zillow/get/property",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.zillow.com/homedetails/18-Zelma-Dr-Greenville-SC-29617/11026045_zpid/"},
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
const url = new URL('https://api.okdata.online/v1/zillow/get/property');
url.searchParams.set('url', "https://www.zillow.com/homedetails/18-Zelma-Dr-Greenville-SC-29617/11026045_zpid/");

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
    "capability": "zillow.get.property",
    "url": "https://www.zillow.com/homedetails/18-Zelma-Dr-Greenville-SC-29617/11026045_zpid/"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Zillow home details and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "11026045",
      "url": "https://www.zillow.com/homedetails/18-Zelma-Dr-Greenville-SC-29617/11026045_zpid/",
      "address": null,
      "city": null,
      "state": "SC",
      "postal_code": "29617",
      "status": null,
      "price": null,
      "currency": "USD",
      "type": "single_family",
      "beds": 3,
      "baths": 3,
      "area_sqft": 2200,
      "lot_sqft": 16117,
      "year_built": 1966,
      "listed_at": null,
      "sold_at": "2015-09-24T00:00:00Z",
      "sold_price": 203500,
      "estimate": 406200,
      "rent_estimate": 2164,
      "tax_assessed_value": null,
      "days_on_market": 4107,
      "broker": null,
      "image_url": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "zillow.get.property",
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

### How much does the Zillow home details API cost?

One call costs $0.0035 and returns one property. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Zillow account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Zillow; nothing is fetched with your own Zillow account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Zillow does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Zillow endpoints

- [Zillow home search](https://okdata.online/apis/zillow/properties/search/): $0.0035 per call · about 20 results per page
