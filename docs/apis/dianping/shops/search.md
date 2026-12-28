# Dianping shop search by name API

> Find a Dianping shop's ID from its name and city: up to 5 shops in one answer, the best match first, each with the shop ID, the name with its branch, the link and the rank; ext has the branch, match and, on an uncertain row, uncertain_reason. match is exact when the name, the branch and the city all fit the shop you named. Otherwise it is uncertain, for one of three reasons: city_unconfirmed (the name fits, the city could not be confirmed), no_branch_given (you gave a brand alone and this is one of its shops in the city) or branch_name_differs (the same brand, another branch). For a chain, put the branch in brackets after the name, as Dianping writes it. The ID or the link goes to dianping.get.shop for the rating, average spend, coordinates and opening hours; check an uncertain row there before you rely on it.

Canonical page: https://okdata.online/apis/dianping/shops/search/

- **Endpoint**: `GET /v1/dianping/search/shops`
- **ID**: `dianping.search.shops`
- **Price**: $0.06 per call · about 5 results per page
- **Returns**: a page of about 5 results (`data.items`, Place objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Word of mouth

## Price

One call costs $0.06 and returns one page of about 5 results. Collecting 1,000 results takes about 200 calls, $12.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | The shop's name in Chinese as Dianping writes it, 2 to 80 characters. For a chain, add the branch in brackets, such as 海底捞火锅(吴中路店); the brand alone lists up to 5 of its shops in the city. (e.g. `海底捞火锅(吴中路店)`) |
| `city` | string | yes |  | The city the shop is in, by its Chinese name, such as 上海 or 西安. (e.g. `上海`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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
curl -G "https://api.okdata.online/v1/dianping/search/shops" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=海底捞火锅(吴中路店)' \
  --data-urlencode 'city=上海'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/dianping/search/shops",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "海底捞火锅(吴中路店)", "city": "上海"},
    timeout=160,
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
const url = new URL('https://api.okdata.online/v1/dianping/search/shops');
url.searchParams.set('query', "海底捞火锅(吴中路店)");
url.searchParams.set('city', "上海");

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
    "capability": "dianping.search.shops",
    "query": "海底捞火锅(吴中路店)",
    "city": "上海"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Dianping shop search by name and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "57770318",
        "name": "阿东永安粿条",
        "url": "https://www.dianping.com/shop/57770318",
        "category": null,
        "categories": null,
        "address": null,
        "phone": null,
        "website": null,
        "rating": null,
        "reviews": null,
        "price_level": null,
        "latitude": null,
        "longitude": null,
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
    "capability": "dianping.search.shops",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
    },
    "unavailable": {
      "category": "capability",
      "categories": "capability",
      "rating": "capability",
      "price_level": "capability",
      "latitude": "capability",
      "longitude": "capability",
      "open_state": "capability",
      "thumbnail_url": "capability"
    },
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Dianping shop search by name API cost?

One call costs $0.06 and returns one page of about 5 results. Collecting 1,000 results takes about 200 calls, $12.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a Dianping (大众点评) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Dianping (大众点评); nothing is fetched with your own Dianping (大众点评) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Dianping (大众点评) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Dianping (大众点评) endpoints

- [Dianping shop details](https://okdata.online/apis/dianping/shops/get/): $0.007 per call
- [Dianping review note](https://okdata.online/apis/dianping/notes/get/): $0.035 per call
- [Dianping Must-Eat List](https://okdata.online/apis/dianping/must_eat/shops/list/): $0.06 per call · about 157 results per page
- [Dianping Must-Eat List cities](https://okdata.online/apis/dianping/must_eat/cities/list/): $0.007 per call · about 264 results per page
- [Dianping Must-Play List](https://okdata.online/apis/dianping/must_play/places/list/): $0.06 per call · about 101 results per page
- [Dianping Must-Play List cities](https://okdata.online/apis/dianping/must_play/cities/list/): $0.007 per call · about 230 results per page
- [Dianping Must-Stay List](https://okdata.online/apis/dianping/must_stay/hotels/list/): $0.06 per call · about 47 results per page
- [Dianping Must-Stay List cities](https://okdata.online/apis/dianping/must_stay/cities/list/): $0.007 per call · about 33 results per page
- [Dianping hot ranking](https://okdata.online/apis/dianping/rankings/shops/list/): $0.06 per call · about 18 results per page
- [Dianping hot ranking by area](https://okdata.online/apis/dianping/rankings/areas/list/): $0.007 per call · about 10 results per page
