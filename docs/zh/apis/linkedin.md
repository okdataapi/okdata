# LinkedIn API

> 按关键词或公司查招聘职位，公司主页和公司动态，以及单条公开帖子。

网页版：https://okdata.online/zh/apis/linkedin/

13 个接口，每次 $0.005 到 $0.12。地区：海外。不需要LinkedIn账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [LinkedIn 职位搜索](https://okdata.online/zh/apis/linkedin/jobs/search/) | `linkedin.search.jobs` | Job[] | $0.075/次 · 每页约 10 条结果 |
| [LinkedIn 职位详情](https://okdata.online/zh/apis/linkedin/jobs/get/) | `linkedin.jobs.get` | Job | $0.075/次 |
| [LinkedIn 公司主页](https://okdata.online/zh/apis/linkedin/companies/get/) | `linkedin.get.company` | Account | $0.075/次 |
| [LinkedIn 公司搜索](https://okdata.online/zh/apis/linkedin/companies/search/) | `linkedin.search.companies` | Account[] | $0.009/次 · 每页约 10 个账号 |
| [LinkedIn 公司职位](https://okdata.online/zh/apis/linkedin/companies/jobs/list/) | `linkedin.companies.jobs.list` | Job[] | $0.075/次 · 每页约 10 条结果 |
| [LinkedIn 公司动态](https://okdata.online/zh/apis/linkedin/companies/posts/list/) | `linkedin.list.company_posts` | Post[] | $0.12/次 · 每页约 10 条帖子 |
| [LinkedIn 帖子详情](https://okdata.online/zh/apis/linkedin/posts/get/) | `linkedin.get.post` | Post | $0.022/次 |
| [LinkedIn 帖子搜索](https://okdata.online/zh/apis/linkedin/posts/search/) | `linkedin.search.posts` | Post[] | $0.005/次 · 每页约 10 条帖子 |
| [LinkedIn 帖子评论](https://okdata.online/zh/apis/linkedin/posts/comments/list/) | `linkedin.list.post_comments` | Comment[] | $0.12/次 · 每页约 10 条评论 |
| [LinkedIn 广告库搜索](https://okdata.online/zh/apis/linkedin/ads/search/) | `linkedin.search.ads` | Ad[] | $0.005/次 · 每页约 24 条广告 |
| [LinkedIn 广告详情](https://okdata.online/zh/apis/linkedin/ads/get/) | `linkedin.get.ad` | Ad | $0.005/次 |
| [LinkedIn 视频字幕](https://okdata.online/zh/apis/linkedin/posts/transcript/get/) | `linkedin.get.post_transcript` | Transcript | $0.005/次 |
| [LinkedIn 个人帖子](https://okdata.online/zh/apis/linkedin/users/posts/list/) | `linkedin.list.user_posts` | Post[] | $0.12/次 · 每页约 20 条帖子 |

## 适合做什么

- 竞品监控: `linkedin.search.jobs`, `linkedin.jobs.get`, `linkedin.get.company`, `linkedin.search.companies`, `linkedin.companies.jobs.list`, `linkedin.list.company_posts`, `linkedin.get.post`, `linkedin.search.ads`, `linkedin.list.user_posts`
- 内容调研: `linkedin.list.company_posts`, `linkedin.get.post`, `linkedin.search.posts`, `linkedin.list.post_comments`, `linkedin.get.post_transcript`, `linkedin.list.user_posts`
- 热点研究: `linkedin.search.posts`
- 口碑分析: `linkedin.list.post_comments`
- 广告情报: `linkedin.search.ads`, `linkedin.get.ad`
- 视频转文字: `linkedin.get.post_transcript`
