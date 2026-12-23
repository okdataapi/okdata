# Expedia hotel search API

> Hotels on Expedia for a destination, about 24 a page: name, link, guest rating in stars out of 5 (the score out of 10 in ext.score, its label in ext.rating_label), how many reviews, the price a night and in total in US dollars (ext.price_per_night, ext.price_total), the discount, the area and a photo. sort orders by price, rating or distance instead of Expedia's own order.

Canonical page: https://okdata.online/apis/expedia/hotels/search/

- **Endpoint**: `GET /v1/expedia/search/hotels`
- **ID**: `expedia.search.hotels`
- **Price**: $0.0035 per call · about 24 results per page
- **Returns**: a page of about 24 results (`data.items`, Place objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.0035 and returns one page of about 24 results. Collecting 1,000 results takes about 42 calls, $0.147 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `Paris`) |
| `sort` | string: recommended / price_asc / price_desc / top_rated / distance | no | `recommended` | Order: Expedia's recommended order (the default), price_asc, price_desc, top_rated or distance. |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Place](https://okdata.online/docs/objects/place/).

| Field | Type | Description |
|---|---|---|
| `id` | string | The place's ID on its platform (Google's place ID on Google Maps). |
| `name` | string | Business name. |
| `url` | string \| null | The place on its platform. |
| `category` | string \| null | The main category, in the platform's words. |
| `categories` | string[] \| null | All its categories. |
| `address` | string \| null | Street address. |
| `phone` | string \| null | The business's phone number. |
| `website` | string \| null | The business's website. |
| `rating` | number \| null | Average stars, 1 to 5. |
| `reviews` | integer \| null | Number of reviews. |
| `price_level` | string \| null | "$$" and the like, where the platform shows a price level. |
| `latitude` | number \| null | Latitude. |
| `longitude` | number \| null | Longitude. |
| `hours` | object \| null | Opening hours by weekday, as Google prints them. |
| `open_state` | string \| null | Open or closed now, as Google says it at fetch time. |
| `description` | string \| null | The platform's short description of the place. |
| `thumbnail_url` | string \| null | Photo. |
| `rank` | integer \| null | Place in the results, from 1. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/expedia/search/hotels" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=Paris'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/expedia/search/hotels",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "Paris"},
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
const url = new URL('https://api.okdata.online/v1/expedia/search/hotels');
url.searchParams.set('query', "Paris");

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
    "capability": "expedia.search.hotels",
    "query": "Paris"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Expedia hotel search and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "969939",
        "name": "Park Hyatt Tokyo",
        "url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information",
        "category": "Hotel",
        "categories": null,
        "address": "3-7-1-2 Nishi Shinjuku, Tokyo, Tokyo-to, 163-1055, JPN",
        "phone": null,
        "website": null,
        "rating": 4.8,
        "reviews": 943,
        "price_level": null,
        "latitude": 30.2954696,
        "longitude": -97.7839512,
        "hours": {
          "monday": "7 AM–12 AM"
        },
        "open_state": null,
        "description": null,
        "thumbnail_url": null,
        "rank": 1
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
    "capability": "expedia.search.hotels",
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

### How much does the Expedia hotel search API cost?

One call costs $0.0035 and returns one page of about 24 results. Collecting 1,000 results takes about 42 calls, $0.147 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Expedia account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Expedia; nothing is fetched with your own Expedia account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Expedia does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Expedia endpoints

- [Expedia hotel details](https://okdata.online/apis/expedia/hotels/get/): $0.0035 per call
- [Expedia hotel reviews](https://okdata.online/apis/expedia/hotels/reviews/list/): $0.0035 per call · about 20 reviews per page
- [Expedia car rental search](https://okdata.online/apis/expedia/car_rentals/search/): $0.0035 per call · about 20 products per page
