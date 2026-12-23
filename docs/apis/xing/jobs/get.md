# XING job details API

> One XING job by its link: title, company and its page, place and country, salary range, employment type, career level, discipline and industry, remote option (ext.remote_option), the company's size, keywords, language, posting and closing dates, and the full description with emails and phone numbers cut out.

Canonical page: https://okdata.online/apis/xing/jobs/get/

- **Endpoint**: `GET /v1/xing/get/job`
- **ID**: `xing.get.job`
- **Price**: $0.0035 per call
- **Returns**: one Job object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.0035 and returns one job. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The job's XING link, as in the url of xing.search.jobs rows. (e.g. `https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530`) |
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
curl -G "https://api.okdata.online/v1/xing/get/job" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/xing/get/job",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530"},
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
const url = new URL('https://api.okdata.online/v1/xing/get/job');
url.searchParams.set('url', "https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530");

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
    "capability": "xing.get.job",
    "url": "https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use XING job details and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "159649381.8ff46c",
      "url": "https://www.xing.com/jobs/berlin-quereinsteiger-data-engineer-159649381",
      "title": "Quereinsteiger Data Engineer (m/w/d)",
      "company_id": null,
      "company_name": "StackFuel GmbH",
      "company_url": "https://www.linkedin.com/company/amazon-web-services",
      "location": "Berlin",
      "country": "US",
      "employment_type": "Full-time",
      "seniority": "Mid-Senior level",
      "remote": null,
      "posted_at": "2026-11-21T00:00:00Z",
      "applicants": 48,
      "salary_min": 41000,
      "salary_max": 61500,
      "salary_currency": "EUR",
      "salary_period": "year",
      "description": "As a Data Engineer you will enable data-driven decision making."
    }
  },
  "warnings": [],
  "meta": {
    "capability": "xing.get.job",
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

### How much does the XING job details API cost?

One call costs $0.0035 and returns one job. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a XING account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from XING; nothing is fetched with your own XING account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if XING does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More XING endpoints

- [XING job search](https://okdata.online/apis/xing/jobs/search/): $0.0035 per call · about 20 results per page
- [XING company page](https://okdata.online/apis/xing/companies/get/): $0.0035 per call
