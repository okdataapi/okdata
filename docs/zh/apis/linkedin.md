# LinkedIn API

> 按关键词或公司查招聘职位，公司主页和公司动态，以及单条公开帖子。

网页版：https://okdata.online/zh/apis/linkedin/

8 个接口，每次 $0.004 到 $0.10。地区：海外。不需要LinkedIn账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [LinkedIn 职位搜索](https://okdata.online/zh/apis/linkedin/jobs/search/) | `linkedin.jobs.search` | Job[] | $0.058/次 · 每页约 10 条结果 |
| [LinkedIn 职位详情](https://okdata.online/zh/apis/linkedin/jobs/get/) | `linkedin.jobs.get` | Job | $0.058/次 |
| [LinkedIn 公司主页](https://okdata.online/zh/apis/linkedin/companies/get/) | `linkedin.companies.get` | Account | $0.058/次 |
| [LinkedIn 公司职位](https://okdata.online/zh/apis/linkedin/companies/jobs/list/) | `linkedin.companies.jobs.list` | Job[] | $0.058/次 · 每页约 10 条结果 |
| [LinkedIn 公司动态](https://okdata.online/zh/apis/linkedin/companies/posts/list/) | `linkedin.companies.posts.list` | Post[] | $0.10/次 · 每页约 10 条帖子 |
| [LinkedIn 帖子详情](https://okdata.online/zh/apis/linkedin/posts/get/) | `linkedin.posts.get` | Post | $0.016/次 |
| [LinkedIn 帖子搜索](https://okdata.online/zh/apis/linkedin/posts/search/) | `linkedin.posts.search` | Post[] | $0.004/次 · 每页约 10 条帖子 |
| [LinkedIn 帖子评论](https://okdata.online/zh/apis/linkedin/posts/comments/list/) | `linkedin.posts.comments.list` | Comment[] | $0.10/次 · 每页约 10 条评论 |

## 适合做什么

- 竞品监控: `linkedin.jobs.search`, `linkedin.jobs.get`, `linkedin.companies.get`, `linkedin.companies.jobs.list`, `linkedin.companies.posts.list`, `linkedin.posts.get`
- 内容调研: `linkedin.companies.posts.list`, `linkedin.posts.get`, `linkedin.posts.search`, `linkedin.posts.comments.list`
- 热点研究: `linkedin.posts.search`
- 口碑分析: `linkedin.posts.comments.list`
