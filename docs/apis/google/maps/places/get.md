# Google Maps place detail API

> One business on Google Maps: name, categories, address, phone, website, rating, review count, coordinates, opening hours by weekday, description and photos; ext has the city, postal code, country and whether it has closed.

Canonical page: https://okdata.online/apis/google/maps/places/get/

- **Endpoint**: `GET /v1/google/maps/places/get`
- **ID**: `google.maps.places.get`
- **Price**: $0.0035 per call
- **Returns**: one Place object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring, Product research

## Price

One call costs $0.0035 and returns one place. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The place on Google Maps: the url of a google.maps.places.search result (it carries the place ID), or a maps link with query_place_id. (e.g. `https://www.google.com/maps/search/?api=1&query=Caffe%20Umbria&query_place_id=ChIJsQ9HCbEsDogRQOVaQvA1-hs`) |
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
curl -G "https://api.okdata.online/v1/google/maps/places/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.google.com/maps/search/?api=1&query=Caffe%20Umbria&query_place_id=ChIJsQ9HCbEsDogRQOVaQvA1-hs'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/google/maps/places/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.google.com/maps/search/?api=1&query=Caffe%20Umbria&query_place_id=ChIJsQ9HCbEsDogRQOVaQvA1-hs"},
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
const url = new URL('https://api.okdata.online/v1/google/maps/places/get');
url.searchParams.set('url', "https://www.google.com/maps/search/?api=1&query=Caffe%20Umbria&query_place_id=ChIJsQ9HCbEsDogRQOVaQvA1-hs");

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
    "capability": "google.maps.places.get",
    "url": "https://www.google.com/maps/search/?api=1&query=Caffe%20Umbria&query_place_id=ChIJsQ9HCbEsDogRQOVaQvA1-hs"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Google Maps place detail and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "ChIJTWZhRFW1RIYRrdGa7DPzT7w",
      "name": "Mozart's Coffee Roasters",
      "url": "https://www.google.com/maps/place/?q=place_id:ChIJTWZhRFW1RIYRrdGa7DPzT7w",
      "category": "Coffee shop",
      "categories": [
        "Coffee shop",
        "Espresso bar"
      ],
      "address": "3825 Lake Austin Blvd, Austin, TX 78703",
      "phone": "+15124772900",
      "website": "https://mozartscoffee.com/",
      "rating": 4.5,
      "reviews": 11042,
      "price_level": null,
      "latitude": 30.2954696,
      "longitude": -97.7839512,
      "hours": {
        "monday": "7 AM–12 AM"
      },
      "open_state": "Open · Closes 12 AM",
      "description": "Lakeside coffee and desserts, beans roasted on site.",
      "thumbnail_url": null,
      "rank": 1
    }
  },
  "warnings": [],
  "meta": {
    "capability": "google.maps.places.get",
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

### How much does the Google Maps place detail API cost?

One call costs $0.0035 and returns one place. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Google account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Google; nothing is fetched with your own Google account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Google does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Google endpoints

- [Google Ads Transparency advertiser search](https://okdata.online/apis/google/advertisers/search/): $0.005 per call · about 10 advertisers per page
- [Google advertiser ads](https://okdata.online/apis/google/advertisers/ads/list/): $0.005 per call · about 40 ads per page
- [Google web search](https://okdata.online/apis/google/search/): $0.012 per call
- [Google News search](https://okdata.online/apis/google/news/search/): $0.007 per call · about 100 results per page
- [Google Images search](https://okdata.online/apis/google/images/search/): $0.012 per call · about 20 results per page
- [Google Shopping search](https://okdata.online/apis/google/shopping/search/): $0.012 per call · about 40 products per page
- [Google Maps place search](https://okdata.online/apis/google/maps/places/search/): $0.007 per call · about 20 results per page
- [Google Trends trending now](https://okdata.online/apis/google/trends/trending/list/): $0.012 per call · about 100 board entries per page
- [Google search suggestions](https://okdata.online/apis/google/suggestions/list/): $0.012 per call · about 15 board entries per page
- [Google Videos search](https://okdata.online/apis/google/videos/search/): $0.012 per call
- [Google Scholar search](https://okdata.online/apis/google/scholar/search/): $0.012 per call
- [Google Patents search](https://okdata.online/apis/google/patents/search/): $0.012 per call
- [Google Jobs search](https://okdata.online/apis/google/jobs/search/): $0.012 per call · about 10 results per page
- [Google Maps reviews](https://okdata.online/apis/google/maps/places/reviews/list/): $0.0035 per call · about 20 reviews per page
- [Google ad detail](https://okdata.online/apis/google/ads/get/): $0.005 per call
- [Google removed ads](https://okdata.online/apis/google/ads/removed/list/): $0.19 per call · about 100 ads per page
- [Google removed ad detail](https://okdata.online/apis/google/ads/removed/get/): $0.035 per call
- [Google election ads](https://okdata.online/apis/google/ads/political/list/): $0.016 per call · about 100 ads per page
- [Google top election advertisers](https://okdata.online/apis/google/advertisers/political/list/): $0.012 per call · about 100 advertisers per page
- [Google advertiser profile](https://okdata.online/apis/google/advertisers/get/): $0.0035 per call
- [Google Trends interest over time](https://okdata.online/apis/google/trends/interest/history/): $0.022 per call · about 5 results per page
- [Google News top stories](https://okdata.online/apis/google/news/headlines/list/): $0.016 per call · about 20 results per page
- [Google News topics](https://okdata.online/apis/google/news/topics/list/): $0.007 per call · about 10 results per page
- [Google News by topic](https://okdata.online/apis/google/news/topic_articles/list/): $0.016 per call · about 20 results per page
- [Google News local news](https://okdata.online/apis/google/news/local/list/): $0.035 per call · about 20 results per page
- [A publisher's news on Google News](https://okdata.online/apis/google/news/publisher/list/): $0.016 per call · about 20 results per page
- [Google News story coverage](https://okdata.online/apis/google/news/story/list/): $0.016 per call · about 20 results per page
- [Google News breaking news](https://okdata.online/apis/google/news/breaking/list/): $0.016 per call · about 20 results per page
- [Google News about a person, company or place](https://okdata.online/apis/google/news/entity/list/): $0.016 per call · about 20 results per page
- [Google News topic sections](https://okdata.online/apis/google/news/topic_sections/list/): $0.007 per call · about 10 results per page
- [Google News section](https://okdata.online/apis/google/news/section/list/): $0.016 per call · about 20 results per page
- [Google News editions](https://okdata.online/apis/google/news/editions/list/): $0.007 per call · about 50 results per page
- [Google Maps search suggestions](https://okdata.online/apis/google/maps/suggestions/list/): $0.0025 per call · about 5 board entries per page
- [Google Lens search by image](https://okdata.online/apis/google/images/search_by_image/): $0.007 per call · about 60 results per page
- [Google Trends interest by region](https://okdata.online/apis/google/trends/interest/regions/list/): $0.007 per call · about 50 results per page
