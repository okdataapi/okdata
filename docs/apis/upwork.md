# Upwork API

> The freelance work marketplace: a public job posting with its budget or hourly range, skills, proposals and the client's anonymous hiring record.

Canonical page: https://okdata.online/apis/upwork/

2 endpoints, $0.0025 to $0.0035 per call. Region: Global. No Upwork login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Upwork job details](https://okdata.online/apis/upwork/jobs/get/) | `upwork.get.job` | Job | $0.0025 per call |
| [Upwork job search](https://okdata.online/apis/upwork/jobs/search/) | `upwork.search.jobs` | Job[] | $0.0035 per call · about 20 results per page |

## Good for

- Product research: `upwork.get.job`, `upwork.search.jobs`
- Trend research: `upwork.search.jobs`
