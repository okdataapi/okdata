# Pinterest trending keywords API

> Pinterest's trending searches in a country or region, 50 at a time: fastest growing (the default), top monthly, top yearly or seasonal. Each keyword with its rank, interest score, and its week-, month- and year-over-year growth.

Canonical page: https://okdata.online/apis/pinterest/keywords/trending/

- **Endpoint**: `GET /v1/pinterest/trending/keywords`
- **ID**: `pinterest.trending.keywords`
- **Price**: $0.095 per call · about 50 board entries per page
- **Returns**: a page of about 50 board entries (`data.items`, Trend objects)
- **Status**: preview
- **Good for**: Trend research, Content research, Product research

## Price

One call costs $0.095 and returns one page of about 50 board entries. Collecting 1,000 board entries takes about 20 calls, $1.90 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `region` | string | no |  | The country or region: US (the default), CA, GB+IE, DE, FR, IT, ES, BR, MX, AR, CO, AU+NZ, KR, ID, IN, MY, PH, TH, SA, EG, TR, or a group such as DE+AT+CH, SE+DK+FI+NO or NL+BE+LU. (e.g. `US`) |
| `type` | string: growing / monthly / yearly / seasonal | no | `growing` | Which list: growing (fastest growing, the default), monthly, yearly or seasonal. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Trend](https://okdata.online/docs/objects/trend/).

| Field | Type | Description |
|---|---|---|
| `rank` | integer | Position on the board, 1 is the top. |
| `name` | string | The topic or search term. |
| `heat` | number \| null | The heat score the platform shows; scales differ by platform. |
| `url` | string \| null | Link to the topic page, if there is one. |
| `platform` | string | The platform whose list the entry is on, e.g. weibo: what tells entries apart on all.trends.list. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/pinterest/trending/keywords" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/pinterest/trending/keywords",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["rank"], row["name"], row["heat"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/pinterest/trending/keywords');

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.rank, row.name, row.heat);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "pinterest.trending.keywords"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Pinterest trending keywords and show me the top ten right now.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "rank": 1,
        "name": "first snow",
        "heat": 4821000,
        "url": "https://example.com/trend/first-snow",
        "platform": "pinterest"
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
    "capability": "pinterest.trending.keywords",
    "result_status": "complete",
    "billing": {
      "amount": "0.095",
      "currency": "USD",
      "balance_after": "9.905"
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

### How much does the Pinterest trending keywords API cost?

One call costs $0.095 and returns one page of about 50 board entries. Collecting 1,000 board entries takes about 20 calls, $1.90 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.095.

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
- [Pinterest pin search guides](https://okdata.online/apis/pinterest/pins/keywords/list/): $0.06 per call · about 20 results per page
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
