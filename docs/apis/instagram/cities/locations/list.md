# Instagram places in a city API

> The places Instagram's place directory lists in a city, 96 a page, by city ID or city page link: name, location ID and page link. instagram.get.location and instagram.list.location_posts take the ID.

Canonical page: https://okdata.online/apis/instagram/cities/locations/list/

- **Endpoint**: `GET /v1/instagram/list/city_locations`
- **ID**: `instagram.list.city_locations`
- **Price**: $0.0025 per call · about 96 results per page
- **Returns**: a page of about 96 results (`data.items`, Place objects)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.0025 and returns one page of about 96 results. Collecting 1,000 results takes about 11 calls, $0.0275 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The city ID from instagram.list.cities: c and digits. Give id or url. (e.g. `c2728325`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://www.instagram.com/explore/locations/c2728325/midtowneast-united-states/`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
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
curl -G "https://api.okdata.online/v1/instagram/list/city_locations" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=c2728325'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/instagram/list/city_locations",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "c2728325"},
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
const url = new URL('https://api.okdata.online/v1/instagram/list/city_locations');
url.searchParams.set('id', "c2728325");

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
    "capability": "instagram.list.city_locations",
    "id": "c2728325"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Instagram places in a city and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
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
    "capability": "instagram.list.city_locations",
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

### How much does the Instagram places in a city API cost?

One call costs $0.0025 and returns one page of about 96 results. Collecting 1,000 results takes about 11 calls, $0.0275 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a Instagram account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Instagram; nothing is fetched with your own Instagram account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Instagram does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Instagram endpoints

- [Instagram account profile](https://okdata.online/apis/instagram/users/get/): $0.005 per call
- [Instagram account posts](https://okdata.online/apis/instagram/users/posts/list/): $0.005 per call · about 12 posts per page
- [Instagram post detail](https://okdata.online/apis/instagram/posts/get/): $0.005 per call
- [Instagram post comments](https://okdata.online/apis/instagram/posts/comments/list/): $0.005 per call · about 15 comments per page
- [Instagram comment replies](https://okdata.online/apis/instagram/comments/replies/list/): $0.005 per call · about 15 comments per page
- [Instagram hashtag posts](https://okdata.online/apis/instagram/hashtags/posts/list/): $0.005 per call · about 10 posts per page
- [Instagram reel transcript](https://okdata.online/apis/instagram/posts/transcript/get/): $0.005 per call
- [Instagram account search](https://okdata.online/apis/instagram/users/search/): $0.0025 per call · about 20 accounts per page
- [Instagram post and reel files](https://okdata.online/apis/instagram/posts/media/get/): $0.005 per call
- [Instagram Reels search](https://okdata.online/apis/instagram/reels/search/): $0.022 per call · about 20 posts per page
- [Instagram hashtag search](https://okdata.online/apis/instagram/hashtags/search/): $0.005 per call · about 55 results per page
- [Instagram posts at a place](https://okdata.online/apis/instagram/locations/posts/list/): $0.0025 per call · about 12 posts per page
- [Instagram place detail](https://okdata.online/apis/instagram/locations/get/): $0.0025 per call
- [Instagram related accounts](https://okdata.online/apis/instagram/users/related/): $0.005 per call · about 80 accounts per page
- [Instagram account stories](https://okdata.online/apis/instagram/users/stories/list/): $0.005 per call · about 10 posts per page
- [Instagram posts tagging an account](https://okdata.online/apis/instagram/users/tagged_posts/list/): $0.005 per call · about 20 posts per page
- [Instagram Reels using a track](https://okdata.online/apis/instagram/music/reels/list/): $0.0025 per call · about 12 posts per page
- [Instagram recommended Reels](https://okdata.online/apis/instagram/reels/recommended/list/): $0.0025 per call · about 10 posts per page
- [Instagram account reposts](https://okdata.online/apis/instagram/users/reposts/list/): $0.0025 per call · about 12 posts per page
- [Instagram story highlights](https://okdata.online/apis/instagram/users/highlights/list/): $0.0035 per call · about 10 results per page
- [Instagram stories in a highlight](https://okdata.online/apis/instagram/highlights/stories/list/): $0.0025 per call · about 10 posts per page
- [Instagram cities in a country](https://okdata.online/apis/instagram/cities/list/): $0.0025 per call · about 96 results per page
- [Instagram places nearby](https://okdata.online/apis/instagram/locations/related/): $0.0025 per call · about 20 results per page
- [Instagram place search](https://okdata.online/apis/instagram/locations/search/): $0.005 per call · about 30 results per page
- [Instagram music search](https://okdata.online/apis/instagram/music/search/): $0.005 per call · about 10 results per page
- [Instagram Explore posts](https://okdata.online/apis/instagram/explore/posts/list/): $0.0025 per call · about 12 posts per page
- [Instagram account engagement](https://okdata.online/apis/instagram/users/metrics/): $0.0025 per call
- [Instagram post search](https://okdata.online/apis/instagram/posts/search/): $0.022 per call · about 20 posts per page
