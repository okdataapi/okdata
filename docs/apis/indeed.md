# Indeed API

> The largest job site: job search with pay, and employees' ratings of companies. Company data only, never people.

Canonical page: https://okdata.online/apis/indeed/

2 endpoints, $0.0035 per call. Region: Global. No Indeed login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Indeed job search](https://okdata.online/apis/indeed/jobs/search/) | `indeed.jobs.search` | Job[] | $0.0035 per call · about 15 results per page |
| [Indeed company reviews](https://okdata.online/apis/indeed/companies/reviews/list/) | `indeed.companies.reviews.list` | Review[] | $0.0035 per call · about 20 reviews per page |

## Good for

- Competitor monitoring: `indeed.jobs.search`, `indeed.companies.reviews.list`
- Trend research: `indeed.jobs.search`
- Word of mouth: `indeed.companies.reviews.list`
