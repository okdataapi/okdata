# Maoyan cinema showtimes and prices API

> One cinema by ID or link with what it shows: name, address, phone and coordinates (GCJ-02); ext has every film on with each show's time, hall, language and format, price and member price, and the snack deals with prices and sales. Give movie_id to keep one film's shows.

Canonical page: https://okdata.online/apis/maoyan/cinemas/get/

- **Endpoint**: `GET /v1/maoyan/get/cinema`
- **ID**: `maoyan.get.cinema`
- **Price**: $0.035 per call
- **Returns**: one Place object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.035 and returns one place. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The Maoyan cinema ID (the id in the cinema lists). Give id or url. (e.g. `26171`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://m.maoyan.com/shows/26171`) |
| `movie_id` | string | no |  | Only this film's shows: its Maoyan ID or link. (e.g. `1474442`) |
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
curl -G "https://api.okdata.online/v1/maoyan/get/cinema" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=26171'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/maoyan/get/cinema",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "26171"},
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
const url = new URL('https://api.okdata.online/v1/maoyan/get/cinema');
url.searchParams.set('id', "26171");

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
    "capability": "maoyan.get.cinema",
    "id": "26171"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Maoyan cinema showtimes and prices and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "26171",
      "name": "中影千幕影城（新津店）",
      "url": "https://m.maoyan.com/shows/26171",
      "category": null,
      "categories": null,
      "address": "新津区五津镇泰晖城市之星2幢2层",
      "phone": null,
      "website": null,
      "rating": null,
      "reviews": null,
      "price_level": null,
      "latitude": 30.41,
      "longitude": 103.81,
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
    "capability": "maoyan.get.cinema",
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

### How much does the Maoyan cinema showtimes and prices API cost?

One call costs $0.035 and returns one place. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Maoyan (猫眼) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Maoyan (猫眼); nothing is fetched with your own Maoyan (猫眼) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Maoyan (猫眼) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Maoyan (猫眼) endpoints

- [Maoyan cities](https://okdata.online/apis/maoyan/cities/list/): $0.007 per call · about 1174 results per page
- [Maoyan films now showing](https://okdata.online/apis/maoyan/movies/showing/list/): $0.06 per call · about 86 results per page
- [Maoyan films coming soon](https://okdata.online/apis/maoyan/movies/upcoming/list/): $0.48 per call · about 128 results per page
- [Maoyan most anticipated films](https://okdata.online/apis/maoyan/movies/anticipated/list/): $0.035 per call · about 10 results per page
- [Maoyan title search](https://okdata.online/apis/maoyan/movies/search/): $0.06 per call · about 20 results per page
- [Maoyan film details](https://okdata.online/apis/maoyan/movies/get/): $0.035 per call
- [Maoyan short reviews of a film](https://okdata.online/apis/maoyan/movies/comments/list/): $0.035 per call · about 15 reviews per page
- [Maoyan show dates of a film](https://okdata.online/apis/maoyan/movies/dates/list/): $0.007 per call · about 14 results per page
- [Maoyan cinemas showing a film](https://okdata.online/apis/maoyan/movies/cinemas/list/): $0.06 per call · about 100 results per page
- [Maoyan cinema filters for a film](https://okdata.online/apis/maoyan/movies/cinemas/filters/list/): $0.007 per call · about 566 results per page
- [Maoyan cinemas in a city](https://okdata.online/apis/maoyan/cinemas/list/): $0.06 per call · about 100 results per page
- [Maoyan cinema filters](https://okdata.online/apis/maoyan/cinemas/filters/list/): $0.007 per call · about 589 results per page
- [Maoyan daily box office chart](https://okdata.online/apis/maoyan/box_office/daily/list/): $0.24 per call · about 155 results per page
- [Maoyan real-time box office](https://okdata.online/apis/maoyan/box_office/realtime/list/): $0.15 per call · about 102 results per page
- [Maoyan box office of a film by day](https://okdata.online/apis/maoyan/box_office/movies/history/): $0.06 per call · about 30 results per page
