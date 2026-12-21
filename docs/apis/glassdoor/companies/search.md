# Glassdoor company search API

> Employers on Glassdoor by name: overall rating from employees, number of reviews, salary reports and open jobs, headquarters, size and logo.

Canonical page: https://okdata.online/apis/glassdoor/companies/search/

- **Endpoint**: `GET /v1/glassdoor/companies/search`
- **ID**: `glassdoor.companies.search`
- **Price**: $0.0035 per call · about 10 results per page
- **Returns**: a page of about 10 results (`data.items`, Shop objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Word of mouth

## Price

One call costs $0.0035 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $0.35 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `Google`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Shop](https://okdata.online/docs/objects/shop/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Shop or supplier ID: the seller ID on Taobao, the member ID (b2b-…) on 1688. |
| `url` | string \| null | Shop page. |
| `name` | string | Shop or company name. |
| `logo_url` | string \| null | Shop logo. |
| `location` | string \| null | Where it is, as the marketplace shows it. |
| `followers` | integer \| null | People who follow or saved the shop. |
| `ratings` | object \| null | The marketplace's ratings for the shop, by the name it shows, as numbers (5.0, 4.7). |
| `tags` | string[] \| null | Labels the marketplace puts on the shop: factory, flagship, years on the platform, services. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/glassdoor/companies/search" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=Google'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/glassdoor/companies/search",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "Google"},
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
const url = new URL('https://api.okdata.online/v1/glassdoor/companies/search');
url.searchParams.set('query', "Google");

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
    "capability": "glassdoor.companies.search",
    "query": "Google"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Glassdoor company search and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "9079",
        "url": "https://www.glassdoor.com/Overview/Working-at-Google-EI_IE9079.11,17.htm",
        "name": "Google",
        "logo_url": null,
        "location": "Mountain View, CA",
        "followers": 67063,
        "ratings": {
          "综合体验": 4.7
        },
        "tags": [
          "源头工厂"
        ]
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
    "capability": "glassdoor.companies.search",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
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

### How much does the Glassdoor company search API cost?

One call costs $0.0035 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $0.35 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Glassdoor account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Glassdoor; nothing is fetched with your own Glassdoor account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Glassdoor does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Glassdoor endpoints

- [Glassdoor company profile](https://okdata.online/apis/glassdoor/companies/get/): $0.0035 per call
- [Glassdoor employee reviews](https://okdata.online/apis/glassdoor/companies/reviews/list/): $0.0035 per call · about 20 reviews per page
- [Glassdoor salaries by job title](https://okdata.online/apis/glassdoor/companies/salaries/list/): $0.0035 per call · about 20 results per page
- [Glassdoor company job openings](https://okdata.online/apis/glassdoor/companies/jobs/list/): $0.0035 per call · about 20 results per page
