# Craigslist categories API

> Craigslist's categories, about 180 in one answer: the code (the ext.category of craigslist.get.post answers, such as bik for bicycles), the name and the section it is in (group: for_sale, housing, jobs, services, events and others).

Canonical page: https://okdata.online/apis/craigslist/categories/list/

- **Endpoint**: `GET /v1/craigslist/list/categories`
- **ID**: `craigslist.list.categories`
- **Price**: $0.0025 per call · about 178 results per page
- **Returns**: a page of about 178 results (`data.items`, SearchFilter objects)
- **Status**: preview
- **Good for**: Product research

## Price

One call costs $0.0025 and returns one page of about 178 results. Collecting 1,000 results takes about 6 calls, $0.015 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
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
curl "https://api.okdata.online/v1/craigslist/list/categories" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/craigslist/list/categories",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/craigslist/list/categories');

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
    "capability": "craigslist.list.categories"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Craigslist categories and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "newyork",
        "label": "new york city",
        "group": "US",
        "parent": "NY",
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
    "capability": "craigslist.list.categories",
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

### How much does the Craigslist categories API cost?

One call costs $0.0025 and returns one page of about 178 results. Collecting 1,000 results takes about 6 calls, $0.015 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a Craigslist account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Craigslist; nothing is fetched with your own Craigslist account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Craigslist does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Craigslist endpoints

- [Craigslist city sites](https://okdata.online/apis/craigslist/areas/list/): $0.0025 per call · about 707 results per page
- [Craigslist search suggestions](https://okdata.online/apis/craigslist/suggestions/list/): $0.0025 per call · about 12 board entries per page
- [Craigslist listing search](https://okdata.online/apis/craigslist/posts/search/): $0.0035 per call · about 20 posts per page
- [Craigslist listing details](https://okdata.online/apis/craigslist/posts/get/): $0.0025 per call
