# Job

> A job posting: title, employer, place, type, seniority, pay where given and the description.

Canonical page: https://okdata.online/docs/objects/job/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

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

## Endpoints that return a Job

- [LinkedIn job search](https://okdata.online/apis/linkedin/jobs/search/) (`linkedin.search.jobs`): $0.075 per call · about 10 results per page
- [LinkedIn job details](https://okdata.online/apis/linkedin/jobs/get/) (`linkedin.jobs.get`): $0.075 per call
- [LinkedIn company jobs](https://okdata.online/apis/linkedin/companies/jobs/list/) (`linkedin.companies.jobs.list`): $0.075 per call · about 10 results per page
- [Google Jobs search](https://okdata.online/apis/google/jobs/search/) (`google.jobs.search`): $0.012 per call · about 10 results per page
- [Glassdoor salaries by job title](https://okdata.online/apis/glassdoor/companies/salaries/list/) (`glassdoor.companies.salaries.list`): $0.0035 per call · about 20 results per page
- [Glassdoor company job openings](https://okdata.online/apis/glassdoor/companies/jobs/list/) (`glassdoor.companies.jobs.list`): $0.0035 per call · about 20 results per page
- [Indeed job search](https://okdata.online/apis/indeed/jobs/search/) (`indeed.jobs.search`): $0.0035 per call · about 15 results per page
- [Upwork job details](https://okdata.online/apis/upwork/jobs/get/) (`upwork.get.job`): $0.0025 per call
- [Upwork job search](https://okdata.online/apis/upwork/jobs/search/) (`upwork.search.jobs`): $0.0035 per call · about 20 results per page
- [XING job search](https://okdata.online/apis/xing/jobs/search/) (`xing.search.jobs`): $0.0035 per call · about 20 results per page
- [XING job details](https://okdata.online/apis/xing/jobs/get/) (`xing.get.job`): $0.0035 per call
