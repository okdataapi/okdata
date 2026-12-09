# LinkedIn API

> Job postings by keyword or company, company pages and their posts, and single public posts.

Canonical page: https://okdata.online/apis/linkedin/

8 endpoints, $0.004 to $0.10 per call. Region: Global. No LinkedIn login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [LinkedIn job search](https://okdata.online/apis/linkedin/jobs/search/) | `linkedin.jobs.search` | Job[] | $0.058 per call · about 10 results per page |
| [LinkedIn job details](https://okdata.online/apis/linkedin/jobs/get/) | `linkedin.jobs.get` | Job | $0.058 per call |
| [LinkedIn company page](https://okdata.online/apis/linkedin/companies/get/) | `linkedin.companies.get` | Account | $0.058 per call |
| [LinkedIn company jobs](https://okdata.online/apis/linkedin/companies/jobs/list/) | `linkedin.companies.jobs.list` | Job[] | $0.058 per call · about 10 results per page |
| [LinkedIn company posts](https://okdata.online/apis/linkedin/companies/posts/list/) | `linkedin.companies.posts.list` | Post[] | $0.10 per call · about 10 posts per page |
| [LinkedIn post detail](https://okdata.online/apis/linkedin/posts/get/) | `linkedin.posts.get` | Post | $0.016 per call |
| [LinkedIn post search](https://okdata.online/apis/linkedin/posts/search/) | `linkedin.posts.search` | Post[] | $0.004 per call · about 10 posts per page |
| [LinkedIn post comments](https://okdata.online/apis/linkedin/posts/comments/list/) | `linkedin.posts.comments.list` | Comment[] | $0.10 per call · about 10 comments per page |

## Good for

- Competitor monitoring: `linkedin.jobs.search`, `linkedin.jobs.get`, `linkedin.companies.get`, `linkedin.companies.jobs.list`, `linkedin.companies.posts.list`, `linkedin.posts.get`
- Content research: `linkedin.companies.posts.list`, `linkedin.posts.get`, `linkedin.posts.search`, `linkedin.posts.comments.list`
- Trend research: `linkedin.posts.search`
- Word of mouth: `linkedin.posts.comments.list`
