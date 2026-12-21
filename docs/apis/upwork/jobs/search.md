# Upwork job search API

> Search Upwork's freelance jobs by keyword, 20 a page: title, description, the fixed budget or hourly range, job type, experience level, duration, proposals so far, skills and when it was posted; where Upwork shows them, the client's country, total spend, rating and payment verification. No client names or contacts.

Canonical page: https://okdata.online/apis/upwork/jobs/search/

- **Endpoint**: `GET /v1/upwork/search/jobs`
- **ID**: `upwork.search.jobs`
- **Price**: $0.0035 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, Job objects)
- **Status**: preview
- **Good for**: Product research, Trend research

## Price

One call costs $0.0035 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.175 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `Python automation`) |
| `job_type` | string: hourly / fixed_price | no |  | Only hourly or only fixed-price jobs. |
| `experience_level` | string: entry_level / intermediate_level / expert_level | no |  | Only jobs asking for this experience level. |
| `sort` | string: relevance / newest / oldest | no | `relevance` | relevance (the default), newest or oldest first. |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Job](https://okdata.online/docs/objects/job/).

| Field | Type | Description |
|---|---|---|
| `id` | string | The posting ID; linkedin.jobs.get takes it. |
| `url` | string | The posting's page. |
| `title` | string | JobPosting title. |
| `company_id` | string \| null | The employer's company ID. |
| `company_name` | string \| null | The employer. |
| `company_url` | string \| null | The employer's company page. |
| `location` | string \| null | Where the job is, as the posting says. |
| `country` | string \| null | ISO country code, where given. |
| `employment_type` | string \| null | Full-time, part-time, contract…, as the posting says. |
| `seniority` | string \| null | Seniority level, as the posting says. |
| `remote` | boolean \| null | Whether it is remote; null where the posting does not say. |
| `posted_at` | string \| null | When it was posted, ISO 8601 in UTC (often day precision). |
| `applicants` | integer \| null | Applicants so far, where shown. |
| `salary_min` | number \| null | Lowest pay offered, where given. |
| `salary_max` | number \| null | Highest pay offered, where given. |
| `salary_currency` | string \| null | Currency of the pay figures. |
| `salary_period` | string \| null | What the pay is per: hour, month, year… |
| `description` | string \| null | The job description; null in results that do not carry it. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/upwork/search/jobs" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=Python automation'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/upwork/search/jobs",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "Python automation"},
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
const url = new URL('https://api.okdata.online/v1/upwork/search/jobs');
url.searchParams.set('query', "Python automation");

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
    "capability": "upwork.search.jobs",
    "query": "Python automation"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Upwork job search and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "~022133104508240591145",
        "url": "https://www.upwork.com/freelance-jobs/apply/~022133104508240591145/",
        "title": "Python Developer for AI Projects",
        "company_id": null,
        "company_name": null,
        "company_url": null,
        "location": "India",
        "country": "IN",
        "employment_type": "part_time",
        "seniority": "intermediate",
        "remote": null,
        "posted_at": "2026-11-21T00:00:00Z",
        "applicants": 48,
        "salary_min": 7,
        "salary_max": 30,
        "salary_currency": "USD",
        "salary_period": "hour",
        "description": "As a Data Engineer you will enable data-driven decision making."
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
    "capability": "upwork.search.jobs",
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

### How much does the Upwork job search API cost?

One call costs $0.0035 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.175 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Upwork account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Upwork; nothing is fetched with your own Upwork account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Upwork does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Upwork endpoints

- [Upwork job details](https://okdata.online/apis/upwork/jobs/get/): $0.0025 per call
