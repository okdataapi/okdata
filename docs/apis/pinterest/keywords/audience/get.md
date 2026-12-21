# Pinterest keyword audience API

> Who searched an English keyword on Pinterest over the past year, in a country or region: the share by age group and by gender.

Canonical page: https://okdata.online/apis/pinterest/keywords/audience/get/

- **Endpoint**: `GET /v1/pinterest/get/keyword_audience`
- **ID**: `pinterest.get.keyword_audience`
- **Price**: $0.035 per call
- **Returns**: one KeywordAudience object (`data.item`)
- **Status**: preview
- **Good for**: Trend research, Ad intelligence

## Price

One call costs $0.035 and returns one keyword_audience. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | An English keyword. (e.g. `home decor`) |
| `region` | string | no |  | The country or region: US (the default), CA, GB+IE, DE, FR, IT, ES, BR, MX, AR, CO, AU+NZ, KR, ID, IN, MY, PH, TH, SA, EG, TR, or a group such as DE+AT+CH, SE+DK+FI+NO or NL+BE+LU. (e.g. `US`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [KeywordAudience](https://okdata.online/docs/objects/keyword_audience/).

| Field | Type | Description |
|---|---|---|
| `keyword` | string | The keyword. |
| `age` | KeywordSegment[] \| null | By age group. |
| `gender` | KeywordSegment[] \| null | By gender. |
| `province` | KeywordSegment[] \| null | By province. |
| `city` | KeywordSegment[] \| null | By city: the largest only, so the shares need not add up to 1. |
| `city_tier` | KeywordSegment[] \| null | By city tier. |
| `interest` | KeywordSegment[] \| null | By interest; the shares need not add up to 1. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/pinterest/get/keyword_audience" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=home decor'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/pinterest/get/keyword_audience",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "home decor"},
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
const url = new URL('https://api.okdata.online/v1/pinterest/get/keyword_audience');
url.searchParams.set('query', "home decor");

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
    "capability": "pinterest.get.keyword_audience",
    "query": "home decor"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Pinterest keyword audience and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "keyword": null,
      "age": [
        {
          "label": null,
          "share": null,
          "tgi": null
        }
      ],
      "gender": [
        {
          "label": null,
          "share": null,
          "tgi": null
        }
      ],
      "province": [
        {
          "label": null,
          "share": null,
          "tgi": null
        }
      ],
      "city": [
        {
          "label": null,
          "share": null,
          "tgi": null
        }
      ],
      "city_tier": [
        {
          "label": null,
          "share": null,
          "tgi": null
        }
      ],
      "interest": [
        {
          "label": null,
          "share": null,
          "tgi": null
        }
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "pinterest.get.keyword_audience",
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

### How much does the Pinterest keyword audience API cost?

One call costs $0.035 and returns one keyword_audience. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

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
