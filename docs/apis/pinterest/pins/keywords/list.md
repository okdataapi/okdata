# Pinterest pin search guides API

> The search words Pinterest shows with one pin (its search guides), up to 20 in its order, each with its search link. See which searches a product or idea is found through.

Canonical page: https://okdata.online/apis/pinterest/pins/keywords/list/

- **Endpoint**: `GET /v1/pinterest/list/pin_keywords`
- **ID**: `pinterest.list.pin_keywords`
- **Price**: $0.06 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, KeywordRelated objects)
- **Status**: preview
- **Good for**: Trend research, Product research

## Price

One call costs $0.06 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $3.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The pin ID (digits): the number in a pinterest.com/pin/ link. Give id or url. (e.g. `1115274295193526523`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://www.pinterest.com/pin/1115274295193526523/`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [KeywordRelated](https://okdata.online/docs/objects/keyword_related/).

| Field | Type | Description |
|---|---|---|
| `keyword` | string | The related keyword. |
| `related_to` | string | The keyword asked about. |
| `relation` | string \| null | How it relates: searched together (query), appears together in content (posts), searched before (prior) or after (after), or suggested as you type (suggestion). |
| `rank` | integer \| null | Position among the keywords of the same relation, from 1. |
| `relevance` | number \| null | How closely it is related, 0 to 1. |
| `search_index` | integer \| null | Its search index (the platform's measure, not a count); null where the platform gives none. |
| `composite_index` | integer \| null | Its composite index (the platform's measure of attention, not a count). |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/pinterest/list/pin_keywords" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1115274295193526523'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/pinterest/list/pin_keywords",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1115274295193526523"},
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
const url = new URL('https://api.okdata.online/v1/pinterest/list/pin_keywords');
url.searchParams.set('id', "1115274295193526523");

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
    "capability": "pinterest.list.pin_keywords",
    "id": "1115274295193526523"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Pinterest pin search guides and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "keyword": null,
        "related_to": null,
        "relation": null,
        "rank": null,
        "relevance": null,
        "search_index": null,
        "composite_index": null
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
    "capability": "pinterest.list.pin_keywords",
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

### How much does the Pinterest pin search guides API cost?

One call costs $0.06 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $3.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a Pinterest account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Pinterest; nothing is fetched with your own Pinterest account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Pinterest does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Pinterest endpoints

- [Pinterest pin search](https://okdata.online/apis/pinterest/pins/search/): $0.005 per call · about 20 posts per page
- [Pinterest pin detail](https://okdata.online/apis/pinterest/pins/get/): $0.005 per call
- [Pinterest board pins](https://okdata.online/apis/pinterest/boards/pins/list/): $0.005 per call · about 16 posts per page
- [Pinterest account pins](https://okdata.online/apis/pinterest/users/pins/list/): $0.005 per call · about 15 posts per page
- [Pinterest account Idea Pins](https://okdata.online/apis/pinterest/users/idea_pins/list/): $0.06 per call · about 15 posts per page
- [Pinterest search within an account](https://okdata.online/apis/pinterest/users/pins/search/): $0.06 per call · about 25 posts per page
- [Pinterest related pins](https://okdata.online/apis/pinterest/pins/related/): $0.005 per call · about 12 posts per page
- [Pinterest board ideas](https://okdata.online/apis/pinterest/boards/pins/related/): $0.045 per call · about 25 posts per page
- [Pinterest search by image](https://okdata.online/apis/pinterest/pins/search_by_image/): $0.06 per call · about 25 posts per page
- [Pinterest trending keywords](https://okdata.online/apis/pinterest/keywords/trending/): $0.095 per call · about 50 board entries per page
- [Pinterest product categories](https://okdata.online/apis/pinterest/product_categories/list/): $0.0025 per call · about 400 results per page
- [Pinterest product category trend](https://okdata.online/apis/pinterest/product_categories/history/): $0.007 per call
- [Pinterest Today](https://okdata.online/apis/pinterest/today/articles/list/): $0.06 per call · about 10 articles per page
- [Pinterest featured boards](https://okdata.online/apis/pinterest/boards/featured/list/): $0.06 per call · about 10 results per page
- [Pinterest merchant status](https://okdata.online/apis/pinterest/merchants/get/): $0.012 per call
- [Pinterest interest search](https://okdata.online/apis/pinterest/interests/search/): $0.06 per call · about 25 results per page
- [Pinterest shopping search](https://okdata.online/apis/pinterest/products/search/): $0.06 per call · about 15 products per page
- [Pinterest board](https://okdata.online/apis/pinterest/boards/get/): $0.0035 per call
- [Pinterest board search](https://okdata.online/apis/pinterest/boards/search/): $0.06 per call · about 50 results per page
- [Pinterest account's boards](https://okdata.online/apis/pinterest/users/boards/list/): $0.0035 per call · about 20 results per page
- [Newest pins on a Pinterest board](https://okdata.online/apis/pinterest/boards/pins/newest/list/): $0.0035 per call · about 50 posts per page
- [Pinterest board sections](https://okdata.online/apis/pinterest/boards/sections/list/): $0.095 per call · about 25 results per page
- [Pins in a board section](https://okdata.online/apis/pinterest/boards/sections/pins/list/): $0.035 per call · about 25 posts per page
- [Pinterest pin comments](https://okdata.online/apis/pinterest/pins/comments/list/): $0.035 per call · about 20 comments per page
- [Pinterest comment replies](https://okdata.online/apis/pinterest/comments/replies/list/): $0.075 per call · about 20 comments per page
- [Pinterest search suggestions](https://okdata.online/apis/pinterest/keywords/related/): $0.005 per call · about 12 results per page
- [Pinterest search refinements](https://okdata.online/apis/pinterest/keywords/refinements/list/): $0.0035 per call · about 40 results per page
- [Pinterest keyword audience](https://okdata.online/apis/pinterest/keywords/audience/get/): $0.035 per call
- [Pinterest related searches' trend](https://okdata.online/apis/pinterest/keywords/related/history/): $0.0025 per call · about 5 results per page
- [Pinterest holidays and seasons](https://okdata.online/apis/pinterest/seasonal_moments/list/): $0.0025 per call · about 20 results per page
- [Pinterest interests](https://okdata.online/apis/pinterest/interests/list/): $0.0025 per call · about 20 results per page
- [Pinterest interest](https://okdata.online/apis/pinterest/interests/get/): $0.0025 per call
- [Pinterest interest pins](https://okdata.online/apis/pinterest/interests/pins/list/): $0.06 per call · about 80 posts per page
- [Pinterest trend reports](https://okdata.online/apis/pinterest/trend_reports/list/): $0.0025 per call · about 10 results per page
- [Pinterest trending topics](https://okdata.online/apis/pinterest/topics/trending/): $0.0025 per call · about 10 results per page
- [Pinterest trending product categories](https://okdata.online/apis/pinterest/product_categories/trending/): $0.0025 per call · about 60 results per page
- [Pinterest account](https://okdata.online/apis/pinterest/users/get/): $0.0035 per call
- [Pinterest account search](https://okdata.online/apis/pinterest/users/search/): $0.06 per call · about 50 accounts per page
- [Pinterest account's saved pins](https://okdata.online/apis/pinterest/users/saved_pins/list/): $0.0025 per call · about 25 posts per page
