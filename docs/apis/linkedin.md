# LinkedIn API

> Job postings by keyword or company, company pages and their posts, and single public posts.

Canonical page: https://okdata.online/apis/linkedin/

13 endpoints, $0.005 to $0.12 per call. Region: Global. No LinkedIn login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [LinkedIn job search](https://okdata.online/apis/linkedin/jobs/search/) | `linkedin.search.jobs` | Job[] | $0.075 per call · about 10 results per page |
| [LinkedIn job details](https://okdata.online/apis/linkedin/jobs/get/) | `linkedin.jobs.get` | Job | $0.075 per call |
| [LinkedIn company page](https://okdata.online/apis/linkedin/companies/get/) | `linkedin.get.company` | Account | $0.075 per call |
| [LinkedIn company search](https://okdata.online/apis/linkedin/companies/search/) | `linkedin.search.companies` | Account[] | $0.009 per call · about 10 accounts per page |
| [LinkedIn company jobs](https://okdata.online/apis/linkedin/companies/jobs/list/) | `linkedin.companies.jobs.list` | Job[] | $0.075 per call · about 10 results per page |
| [LinkedIn company posts](https://okdata.online/apis/linkedin/companies/posts/list/) | `linkedin.list.company_posts` | Post[] | $0.12 per call · about 10 posts per page |
| [LinkedIn post detail](https://okdata.online/apis/linkedin/posts/get/) | `linkedin.get.post` | Post | $0.022 per call |
| [LinkedIn post search](https://okdata.online/apis/linkedin/posts/search/) | `linkedin.search.posts` | Post[] | $0.005 per call · about 10 posts per page |
| [LinkedIn post comments](https://okdata.online/apis/linkedin/posts/comments/list/) | `linkedin.list.post_comments` | Comment[] | $0.12 per call · about 10 comments per page |
| [LinkedIn Ad Library search](https://okdata.online/apis/linkedin/ads/search/) | `linkedin.search.ads` | Ad[] | $0.005 per call · about 24 ads per page |
| [LinkedIn ad detail](https://okdata.online/apis/linkedin/ads/get/) | `linkedin.get.ad` | Ad | $0.005 per call |
| [LinkedIn video transcript](https://okdata.online/apis/linkedin/posts/transcript/get/) | `linkedin.get.post_transcript` | Transcript | $0.005 per call |
| [LinkedIn member posts](https://okdata.online/apis/linkedin/users/posts/list/) | `linkedin.list.user_posts` | Post[] | $0.12 per call · about 20 posts per page |

## Good for

- Competitor monitoring: `linkedin.search.jobs`, `linkedin.jobs.get`, `linkedin.get.company`, `linkedin.search.companies`, `linkedin.companies.jobs.list`, `linkedin.list.company_posts`, `linkedin.get.post`, `linkedin.search.ads`, `linkedin.list.user_posts`
- Content research: `linkedin.list.company_posts`, `linkedin.get.post`, `linkedin.search.posts`, `linkedin.list.post_comments`, `linkedin.get.post_transcript`, `linkedin.list.user_posts`
- Trend research: `linkedin.search.posts`
- Word of mouth: `linkedin.list.post_comments`
- Ad intelligence: `linkedin.search.ads`, `linkedin.get.ad`
- Transcripts: `linkedin.get.post_transcript`
