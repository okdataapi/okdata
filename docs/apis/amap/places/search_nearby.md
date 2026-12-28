# Amap nearby place search API

> Shops and places on Amap (Gaode Maps) for a keyword around a point in mainland China, in Amap's order (not nearest first), 20 a page and 100 a search at most, each with how far it is from the point in metres (ext.distance_m) and the rest as amap.search.places gives it: Amap's place ID, name, link, category (categories has the path), address, coordinates (latitude and longitude in GCJ-02, the system Amap uses), the rating out of 5, the number of reviews, the spend per person in yuan (price_level) and a photo; ext has the province, city, district, area code, business area, floor, brand, tags, Amap's category code, the opening hours as one line, how many people viewed it on Amap in a week and visited it in a month, how many saved it, the dishes or services ordered most, what visitors mention most, up to 10 photos and how many there are. Phone numbers are not included. Give the point as longitude,latitude in GCJ-02, such as the coordinates amap.search.places returns.

Canonical page: https://okdata.online/apis/amap/places/search_nearby/

- **Endpoint**: `GET /v1/amap/search/nearby_places`
- **ID**: `amap.search.nearby_places`
- **Price**: $0.12 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, Place objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Product research

## Price

One call costs $0.12 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $6.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | What to look for, such as 咖啡 or 药店, up to 60 characters; Chinese finds the most, English works too. (e.g. `咖啡`) |
| `location` | string | yes |  | The point to search around, as longitude,latitude (longitude first) in GCJ-02, the system Amap uses, such as 121.4737,31.2304: the longitude and latitude amap.search.places returns work here. (e.g. `121.4737,31.2304`) |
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
curl -G "https://api.okdata.online/v1/amap/search/nearby_places" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=咖啡' \
  --data-urlencode 'location=121.4737,31.2304'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/amap/search/nearby_places",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "咖啡", "location": "121.4737,31.2304"},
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
const url = new URL('https://api.okdata.online/v1/amap/search/nearby_places');
url.searchParams.set('query', "咖啡");
url.searchParams.set('location', "121.4737,31.2304");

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
    "capability": "amap.search.nearby_places",
    "query": "咖啡",
    "location": "121.4737,31.2304"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Amap nearby place search and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "B0KUZSHTQC",
        "name": "八合里潮汕鲜牛肉火锅(深圳中心书城店)",
        "url": "https://www.amap.com/place/B0KUZSHTQC",
        "category": "火锅店",
        "categories": [
          "餐饮服务",
          "中餐厅",
          "火锅店"
        ],
        "address": "福中路206号",
        "phone": null,
        "website": null,
        "rating": 4.4,
        "reviews": 78,
        "price_level": "¥98/人",
        "latitude": 22.545622,
        "longitude": 114.059358,
        "hours": null,
        "open_state": null,
        "description": null,
        "thumbnail_url": "https://store.is.autonavi.com/showpic/7591d4086c68b46974ea11cb97eecfef?operate=original",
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
    "capability": "amap.search.nearby_places",
    "result_status": "complete",
    "billing": {
      "amount": "0.12",
      "currency": "USD",
      "balance_after": "9.88"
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

### How much does the Amap nearby place search API cost?

One call costs $0.12 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $6.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.12.

### Do I need a Amap (高德地图) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Amap (高德地图); nothing is fetched with your own Amap (高德地图) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Amap (高德地图) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Amap (高德地图) endpoints

- [Amap place search](https://okdata.online/apis/amap/places/search/): $0.12 per call · about 20 results per page
