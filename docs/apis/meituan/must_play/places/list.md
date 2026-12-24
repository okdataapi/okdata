# Meituan Must-Play List API

> This year's Must-Play List as Meituan shows it for one city (sights, attractions, venues, malls and restaurants), with Meituan's shop IDs, in one answer: name, link, category, rating out of 5, average spend per person and the list's reasons; ext has the star rating, the neighborhood, landmarks nearby, years on the list, tags and photos. Only the first 5 or so rows carry the name and figures; the rest carry the shop ID and link, which meituan.get.shop reads.

Canonical page: https://okdata.online/apis/meituan/must_play/places/list/

- **Endpoint**: `GET /v1/meituan/list/must_play_places`
- **ID**: `meituan.list.must_play_places`
- **Price**: $0.06 per call · about 56 results per page
- **Returns**: a page of about 56 results (`data.items`, Place objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Trend research

## Price

One call costs $0.06 and returns one page of about 56 results. Collecting 1,000 results takes about 18 calls, $1.08 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `city_id` | string | yes |  | The Meituan city ID from meituan.list.must_play_cities: 1 Beijing, 10 Shanghai, 20 Guangzhou, 30 Shenzhen, 50 Hangzhou, 59 Chengdu (Meituan's own numbering). (e.g. `20`) |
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
curl -G "https://api.okdata.online/v1/meituan/list/must_play_places" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'city_id=20'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/meituan/list/must_play_places",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"city_id": "20"},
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
const url = new URL('https://api.okdata.online/v1/meituan/list/must_play_places');
url.searchParams.set('city_id', "20");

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
    "capability": "meituan.list.must_play_places",
    "city_id": "20"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Meituan Must-Play List and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1017683353",
        "name": "萍姐火锅·公路夜市（中街大悦城店）",
        "url": "https://www.meituan.com/shop/1017683353",
        "category": null,
        "categories": null,
        "address": "大东区大什字街107号",
        "phone": null,
        "website": null,
        "rating": 4.7,
        "reviews": 5984,
        "price_level": "¥84/人",
        "latitude": 41.800989,
        "longitude": 123.468292,
        "hours": {
          "monday": "7 AM–12 AM"
        },
        "open_state": null,
        "description": null,
        "thumbnail_url": null,
        "rank": null
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "meituan.list.must_play_places",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### How much does the Meituan Must-Play List API cost?

One call costs $0.06 and returns one page of about 56 results. Collecting 1,000 results takes about 18 calls, $1.08 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a Meituan (美团) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Meituan (美团); nothing is fetched with your own Meituan (美团) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Meituan (美团) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Meituan (美团) endpoints

- [Meituan cities](https://okdata.online/apis/meituan/cities/list/): $0.009 per call · about 1212 results per page
- [Meituan districts and business areas](https://okdata.online/apis/meituan/areas/list/): $0.009 per call · about 279 results per page
- [Meituan food shops by area](https://okdata.online/apis/meituan/areas/food/list/): $0.007 per call · about 895 results per page
- [Meituan shop details](https://okdata.online/apis/meituan/shops/get/): $0.035 per call
- [Meituan shop photos](https://okdata.online/apis/meituan/shops/photos/list/): $0.035 per call · about 72 results per page
- [Meituan Must-Eat List](https://okdata.online/apis/meituan/must_eat/shops/list/): $0.06 per call · about 85 results per page
- [Meituan Must-Eat List cities](https://okdata.online/apis/meituan/must_eat/cities/list/): $0.007 per call · about 264 results per page
- [Meituan Must-Play List cities](https://okdata.online/apis/meituan/must_play/cities/list/): $0.007 per call · about 230 results per page
