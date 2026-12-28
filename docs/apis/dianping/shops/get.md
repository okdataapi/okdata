# Dianping shop details API

> One Dianping shop by ID or link: name, category, rating out of 5, average spend per person, coordinates (GCJ-02, the system Chinese maps use) and a photo; ext has the opening hours and the menu pictures. These come only when the shop's page shows them: whether it is open now and, in ext, the taste, environment and service scores, the ranking it is on (its rank_key goes to dianping.list.ranking_shops), photo, video and deal counts, the dishes people recommend and its branches.

Canonical page: https://okdata.online/apis/dianping/shops/get/

- **Endpoint**: `GET /v1/dianping/get/shop`
- **ID**: `dianping.get.shop`
- **Price**: $0.007 per call
- **Returns**: one Place object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring, Word of mouth

## Price

One call costs $0.007 and returns one place. 1,000 lookups cost $7.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The Dianping shop ID. Give id or url. (e.g. `57770318`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://www.dianping.com/shop/57770318`) |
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
curl -G "https://api.okdata.online/v1/dianping/get/shop" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=57770318'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/dianping/get/shop",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "57770318"},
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
const url = new URL('https://api.okdata.online/v1/dianping/get/shop');
url.searchParams.set('id', "57770318");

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
    "capability": "dianping.get.shop",
    "id": "57770318"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Dianping shop details and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "57770318",
      "name": "阿东永安粿条",
      "url": "https://www.dianping.com/shop/57770318",
      "category": "快餐简餐",
      "categories": [
        "快餐简餐"
      ],
      "address": null,
      "phone": null,
      "website": null,
      "rating": 4,
      "reviews": null,
      "price_level": "¥27/人",
      "latitude": 26.393961,
      "longitude": 117.791512,
      "hours": {
        "monday": "7 AM–12 AM"
      },
      "open_state": "营业中",
      "description": null,
      "thumbnail_url": null,
      "rank": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "dianping.get.shop",
    "result_status": "complete",
    "billing": {
      "amount": "0.007",
      "currency": "USD",
      "balance_after": "9.993"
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

### How much does the Dianping shop details API cost?

One call costs $0.007 and returns one place. 1,000 lookups cost $7.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Dianping (大众点评) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Dianping (大众点评); nothing is fetched with your own Dianping (大众点评) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Dianping (大众点评) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Dianping (大众点评) endpoints

- [Dianping shop search by name](https://okdata.online/apis/dianping/shops/search/): $0.06 per call · about 5 results per page
- [Dianping review note](https://okdata.online/apis/dianping/notes/get/): $0.035 per call
- [Dianping Must-Eat List](https://okdata.online/apis/dianping/must_eat/shops/list/): $0.06 per call · about 157 results per page
- [Dianping Must-Eat List cities](https://okdata.online/apis/dianping/must_eat/cities/list/): $0.007 per call · about 264 results per page
- [Dianping Must-Play List](https://okdata.online/apis/dianping/must_play/places/list/): $0.06 per call · about 101 results per page
- [Dianping Must-Play List cities](https://okdata.online/apis/dianping/must_play/cities/list/): $0.007 per call · about 230 results per page
- [Dianping Must-Stay List](https://okdata.online/apis/dianping/must_stay/hotels/list/): $0.06 per call · about 47 results per page
- [Dianping Must-Stay List cities](https://okdata.online/apis/dianping/must_stay/cities/list/): $0.007 per call · about 33 results per page
- [Dianping hot ranking](https://okdata.online/apis/dianping/rankings/shops/list/): $0.06 per call · about 18 results per page
- [Dianping hot ranking by area](https://okdata.online/apis/dianping/rankings/areas/list/): $0.007 per call · about 10 results per page
