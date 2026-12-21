# LinkedIn company jobs API

> The jobs a company has open on LinkedIn, optionally by keyword and place: the same fields as job search.

Canonical page: https://okdata.online/apis/linkedin/companies/jobs/list/

- **Endpoint**: `GET /v1/linkedin/companies/jobs/list`
- **ID**: `linkedin.companies.jobs.list`
- **Price**: $0.075 per call · about 10 results per page
- **Returns**: a page of about 10 results (`data.items`, Job objects)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.075 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $7.50 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `company` | string | yes |  | The company: its vanity name (the part after linkedin.com/company/) or its page URL. (e.g. `microsoft`) |
| `query` | string | no |  | Only jobs matching these words. (e.g. `engineer`) |
| `location` | string | no |  | Where, as you would type it on LinkedIn (city, region or country). (e.g. `United States`) |
| `posted_within` | string: all / today / 3days / week / month | no | `all` | Only postings from this recent period. |
| `sort` | string: relevance / date | no | `relevance` | Most relevant (the default) or newest first. |
| `remote_only` | boolean | no | `false` | Only remote jobs. |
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
curl -G "https://api.okdata.online/v1/linkedin/companies/jobs/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'company=microsoft'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/linkedin/companies/jobs/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"company": "microsoft"},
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
const url = new URL('https://api.okdata.online/v1/linkedin/companies/jobs/list');
url.searchParams.set('company', "microsoft");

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
    "capability": "linkedin.companies.jobs.list",
    "company": "microsoft"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use LinkedIn company jobs and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "4493232607",
        "url": "https://www.linkedin.com/jobs/view/4493232607/",
        "title": "Data Engineer",
        "company_id": "2382910",
        "company_name": "Amazon Web Services (AWS)",
        "company_url": "https://www.linkedin.com/company/amazon-web-services",
        "location": "Herndon, VA",
        "country": "US",
        "employment_type": "Full-time",
        "seniority": "Mid-Senior level",
        "remote": null,
        "posted_at": "2026-11-21T00:00:00Z",
        "applicants": 48,
        "salary_min": null,
        "salary_max": null,
        "salary_currency": null,
        "salary_period": null,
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
    "capability": "linkedin.companies.jobs.list",
    "result_status": "complete",
    "billing": {
      "amount": "0.075",
      "currency": "USD",
      "balance_after": "9.925"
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

### How much does the LinkedIn company jobs API cost?

One call costs $0.075 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $7.50 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.075.

### Do I need a LinkedIn account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from LinkedIn; nothing is fetched with your own LinkedIn account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if LinkedIn does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More LinkedIn endpoints

- [LinkedIn job search](https://okdata.online/apis/linkedin/jobs/search/): $0.075 per call · about 10 results per page
- [LinkedIn job details](https://okdata.online/apis/linkedin/jobs/get/): $0.075 per call
- [LinkedIn company page](https://okdata.online/apis/linkedin/companies/get/): $0.075 per call
- [LinkedIn company search](https://okdata.online/apis/linkedin/companies/search/): $0.009 per call · about 10 accounts per page
- [LinkedIn company posts](https://okdata.online/apis/linkedin/companies/posts/list/): $0.12 per call · about 10 posts per page
- [LinkedIn post detail](https://okdata.online/apis/linkedin/posts/get/): $0.022 per call
- [LinkedIn post search](https://okdata.online/apis/linkedin/posts/search/): $0.005 per call · about 10 posts per page
- [LinkedIn post comments](https://okdata.online/apis/linkedin/posts/comments/list/): $0.12 per call · about 10 comments per page
- [LinkedIn Ad Library search](https://okdata.online/apis/linkedin/ads/search/): $0.005 per call · about 24 ads per page
- [LinkedIn ad detail](https://okdata.online/apis/linkedin/ads/get/): $0.005 per call
- [LinkedIn video transcript](https://okdata.online/apis/linkedin/posts/transcript/get/): $0.005 per call
- [LinkedIn member posts](https://okdata.online/apis/linkedin/users/posts/list/): $0.12 per call · about 20 posts per page
