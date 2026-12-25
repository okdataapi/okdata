# Baidu Maps place search API

> Shops and places on Baidu Maps for a keyword in one Chinese city, or one district of it, 10 a page and about 200 a search at most: ID, name, link, category (categories has the path), address, phone, coordinates (latitude and longitude in GCJ-02, the system Amap and Tencent Maps use; ext has Baidu's own BD-09 ones), the number of reviews and a picture; ext has the province, city, district, street, area code, the opening hours as the page writes them, tags and more pictures. The ID goes to baidu.get.map_place.

Canonical page: https://okdata.online/apis/baidu/maps/places/search/

- **Endpoint**: `GET /v1/baidu/search/map_places`
- **ID**: `baidu.search.map_places`
- **Price**: $0.012 per call · about 10 results per page
- **Returns**: a page of about 10 results (`data.items`, Place objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Product research

## Price

One call costs $0.012 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $1.20 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | What to look for, in Chinese, such as 星巴克 or 美容院, up to 200 characters. (e.g. `星巴克`) |
| `city` | string | yes |  | A city in China, in Chinese, such as 广州; county-level cities work too. (e.g. `广州`) |
| `region` | string | no |  | Only one district of the city, in Chinese, such as 天河区; the whole city when left out. (e.g. `天河区`) |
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
curl -G "https://api.okdata.online/v1/baidu/search/map_places" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=星巴克' \
  --data-urlencode 'city=广州'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/baidu/search/map_places",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "星巴克", "city": "广州"},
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
const url = new URL('https://api.okdata.online/v1/baidu/search/map_places');
url.searchParams.set('query', "星巴克");
url.searchParams.set('city', "广州");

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
    "capability": "baidu.search.map_places",
    "query": "星巴克",
    "city": "广州"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Baidu Maps place search and sum up what comes back.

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
    "capability": "baidu.search.map_places",
    "result_status": "complete",
    "billing": {
      "amount": "0.012",
      "currency": "USD",
      "balance_after": "9.988"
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

### How much does the Baidu Maps place search API cost?

One call costs $0.012 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $1.20 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.012.

### Do I need a Baidu account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Baidu; nothing is fetched with your own Baidu account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Baidu does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Baidu endpoints

- [Baidu Index: keyword search index](https://okdata.online/apis/baidu/index/keywords/history/): $0.075 per call
- [Baidu Tieba hot list](https://okdata.online/apis/baidu/tieba/trends/list/): $0.035 per call · about 30 board entries per page
- [Baidu index count for a domain](https://okdata.online/apis/baidu/get/site_index/): $0.005 per call
- [Baidu hot search](https://okdata.online/apis/baidu/trends/list/): $0.0025 per call · about 50 board entries per page
- [Baidu Maps place details](https://okdata.online/apis/baidu/maps/places/get/): $0.022 per call
