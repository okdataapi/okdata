# XING API

> The German-speaking professional network, jobs and companies only: job search by keyword and city with salary ranges, one job's full description, and a company's page with its size, industry, followers and kununu rating. No personal profiles.

Canonical page: https://okdata.online/apis/xing/

3 endpoints, $0.0035 per call. Region: Global. No XING login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [XING job search](https://okdata.online/apis/xing/jobs/search/) | `xing.search.jobs` | Job[] | $0.0035 per call · about 20 results per page |
| [XING job details](https://okdata.online/apis/xing/jobs/get/) | `xing.get.job` | Job | $0.0035 per call |
| [XING company page](https://okdata.online/apis/xing/companies/get/) | `xing.get.company` | Account | $0.0035 per call |

## Good for

- Competitor monitoring: `xing.search.jobs`, `xing.get.job`, `xing.get.company`
- Trend research: `xing.search.jobs`
