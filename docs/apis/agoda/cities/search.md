# Agoda city search API

> Agoda's matches for a city, area, airport or station name in English or Chinese (sometimes a hotel too), up to 20: the Agoda city each is in (id, what agoda.search.hotels takes as city), the name as Agoda shows it (label; airports and stations with their code) and the country code (group). An area, airport or hotel matches with its city's ID, so rows can share one.

Canonical page: https://okdata.online/apis/agoda/cities/search/

- **Endpoint**: `GET /v1/agoda/search/cities`
- **ID**: `agoda.search.cities`
- **Price**: $0.0025 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, SearchFilter objects)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.0025 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | A city, area, airport or station name, in English or Chinese, up to 100 characters. (e.g. `Osaka`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [SearchFilter](https://okdata.online/docs/objects/search_filter/).

| Field | Type | Description |
|---|---|---|
| `id` | string | What to pass back: in the filters parameter, or in the parameter the endpoint names (such as city_id). |
| `label` | string | What the platform shows for it. |
| `group` | string \| null | The group it belongs to. |
| `parent` | string \| null | The option it sits under, such as a city's province. |
| `exclusive` | boolean \| null | Only one option of its group can be given at a time. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/agoda/search/cities" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=Osaka'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/agoda/search/cities",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "Osaka"},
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
const url = new URL('https://api.okdata.online/v1/agoda/search/cities');
url.searchParams.set('query', "Osaka");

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
    "capability": "agoda.search.cities",
    "query": "Osaka"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Agoda city search and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "9590",
        "label": "Osaka",
        "group": "JP",
        "parent": null,
        "exclusive": true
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
    "capability": "agoda.search.cities",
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

### How much does the Agoda city search API cost?

One call costs $0.0025 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a Agoda account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Agoda; nothing is fetched with your own Agoda account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Agoda does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Agoda endpoints

- [Agoda hotel search](https://okdata.online/apis/agoda/hotels/search/): $0.0025 per call · about 20 results per page
- [Agoda hotel reviews](https://okdata.online/apis/agoda/hotels/reviews/list/): $0.0025 per call · about 20 reviews per page
