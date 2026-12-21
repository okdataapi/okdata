# Glassdoor API

> Employers as their staff rate them: company search and profiles, employee reviews, pay by job title and open jobs. Company data only, never people.

Canonical page: https://okdata.online/apis/glassdoor/

5 endpoints, $0.0035 per call. Region: Global. No Glassdoor login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Glassdoor company search](https://okdata.online/apis/glassdoor/companies/search/) | `glassdoor.companies.search` | Shop[] | $0.0035 per call · about 10 results per page |
| [Glassdoor company profile](https://okdata.online/apis/glassdoor/companies/get/) | `glassdoor.companies.get` | Shop | $0.0035 per call |
| [Glassdoor employee reviews](https://okdata.online/apis/glassdoor/companies/reviews/list/) | `glassdoor.companies.reviews.list` | Review[] | $0.0035 per call · about 20 reviews per page |
| [Glassdoor salaries by job title](https://okdata.online/apis/glassdoor/companies/salaries/list/) | `glassdoor.companies.salaries.list` | Job[] | $0.0035 per call · about 20 results per page |
| [Glassdoor company job openings](https://okdata.online/apis/glassdoor/companies/jobs/list/) | `glassdoor.companies.jobs.list` | Job[] | $0.0035 per call · about 20 results per page |

## Good for

- Competitor monitoring: `glassdoor.companies.search`, `glassdoor.companies.get`, `glassdoor.companies.reviews.list`, `glassdoor.companies.salaries.list`, `glassdoor.companies.jobs.list`
- Word of mouth: `glassdoor.companies.search`, `glassdoor.companies.reviews.list`
