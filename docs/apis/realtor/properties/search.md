# Realtor.com home search API

> Homes on Realtor.com in a US ZIP code or city, 20 a page: address, status, price, beds, baths, interior and lot area, year built, home type, when it was listed and last sold, the listing link and a photo. Homes for sale by default; sold, for rent and off the market by status. No agent contact details and no map position.

Canonical page: https://okdata.online/apis/realtor/properties/search/

- **Endpoint**: `GET /v1/realtor/search/properties`
- **ID**: `realtor.search.properties`
- **Price**: $0.0035 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, Property objects)
- **Status**: preview
- **Good for**: Product research, Trend research

## Price

One call costs $0.0035 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.175 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | A US ZIP code (78701) or a city and state (Austin, TX). (e.g. `78701`) |
| `status` | string: for_sale / sold / for_rent / off_market / ready_to_build / new_community | no | `for_sale` | Which homes: for sale (the default), sold, for rent, off the market, ready to build, or new communities. |
| `sort` | string: newest / price_desc / sold_price_desc / recently_sold / recently_updated / bedrooms_desc / lot_size_desc / photo_count_desc | no | `newest` | Order, high to low: newest listings first (the default), list price, sold price, most recently sold, most recently updated, bedrooms, lot size or number of photos. |
| `price_min` | string | no |  | Lowest price in USD. (e.g. `300000`) |
| `price_max` | string | no |  | Highest price in USD. (e.g. `900000`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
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
curl -G "https://api.okdata.online/v1/realtor/search/properties" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=78701'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/realtor/search/properties",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "78701"},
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
const url = new URL('https://api.okdata.online/v1/realtor/search/properties');
url.searchParams.set('query', "78701");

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
    "capability": "realtor.search.properties",
    "query": "78701"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Realtor.com home search and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1862762703",
        "url": "https://www.realtor.com/realestateandhomes-detail/3808-Warm-Meadows-St_Las-Vegas_NV_89129_M18627-62703",
        "address": "3808 Warm Meadows St",
        "city": "Las Vegas",
        "state": "NV",
        "postal_code": "89129",
        "status": "sold",
        "price": 385000,
        "currency": "USD",
        "type": "single_family",
        "beds": 4,
        "baths": 3,
        "area_sqft": 2911,
        "lot_sqft": null,
        "year_built": 1996,
        "listed_at": null,
        "sold_at": "2018-07-27T00:00:00Z",
        "sold_price": 385000,
        "estimate": null,
        "rent_estimate": null,
        "tax_assessed_value": null,
        "days_on_market": null,
        "broker": null,
        "image_url": null
      }
    ]
  },
  "page": {
    "next_cursor": "c1.k3Vq9TzR0bYw2LmXe8NdPa",
    "cursor_expires_at": "2026-11-12T08:00:00Z",
    "has_more": true,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "realtor.search.properties",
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

### How much does the Realtor.com home search API cost?

One call costs $0.0035 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.175 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Realtor.com account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Realtor.com; nothing is fetched with your own Realtor.com account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Realtor.com does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Realtor.com endpoints

- [Realtor.com home details](https://okdata.online/apis/realtor/properties/get/): $0.0035 per call
