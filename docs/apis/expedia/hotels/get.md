# Expedia hotel details API

> One hotel on Expedia by its link: name, kind of property, address, map position, guest rating in stars out of 5 (the score out of 10 in ext.score) with its label, how many reviews, stars, the share of guests who rated each part well (ext.category_ratings, such as cleanliness or staff), the languages spoken and what guests liked, with how often it came up (ext.review_summary). Its reviews are in expedia.list.hotel_reviews.

Canonical page: https://okdata.online/apis/expedia/hotels/get/

- **Endpoint**: `GET /v1/expedia/get/hotel`
- **ID**: `expedia.get.hotel`
- **Price**: $0.0035 per call
- **Returns**: one Place object (`data.item`)
- **Status**: preview
- **Good for**: Product research, Word of mouth

## Price

One call costs $0.0035 and returns one place. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The hotel's Expedia page link, as in the url of expedia.search.hotels rows (Hotels.com hotel links work too). (e.g. `https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information`) |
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
curl -G "https://api.okdata.online/v1/expedia/get/hotel" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/expedia/get/hotel",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information"},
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
const url = new URL('https://api.okdata.online/v1/expedia/get/hotel');
url.searchParams.set('url', "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information");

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
    "capability": "expedia.get.hotel",
    "url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Expedia hotel details and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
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
  },
  "warnings": [],
  "meta": {
    "capability": "expedia.get.hotel",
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

### How much does the Expedia hotel details API cost?

One call costs $0.0035 and returns one place. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Expedia account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Expedia; nothing is fetched with your own Expedia account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Expedia does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Expedia endpoints

- [Expedia hotel search](https://okdata.online/apis/expedia/hotels/search/): $0.0035 per call · about 24 results per page
- [Expedia hotel reviews](https://okdata.online/apis/expedia/hotels/reviews/list/): $0.0035 per call · about 20 reviews per page
- [Expedia car rental search](https://okdata.online/apis/expedia/car_rentals/search/): $0.0035 per call · about 20 products per page
