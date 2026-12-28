# Behance API

> Adobe 旗下的设计作品展示平台，设计师和工作室在这里发布作品：作品搜索、某个设计师或工作室主页上的作品，以及单个作品的浏览量、赞赏数、评论数、标签、所用工具、配色和作品内容。

网页版：https://okdata.online/zh/apis/behance/

3 个接口，每次 $0.0025 到 $0.022。地区：海外。不需要Behance账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Behance 作品搜索](https://okdata.online/zh/apis/behance/projects/search/) | `behance.search.projects` | Post[] | $0.022/次 · 每页约 24 条帖子 |
| [Behance 作品详情](https://okdata.online/zh/apis/behance/projects/get/) | `behance.get.project` | Post | $0.0025/次 |
| [Behance 设计师的作品](https://okdata.online/zh/apis/behance/users/projects/list/) | `behance.list.user_projects` | Post[] | $0.012/次 · 每页约 12 条帖子 |

## 适合做什么

- 内容调研: `behance.search.projects`, `behance.get.project`
- 热点研究: `behance.search.projects`
- 找博主: `behance.list.user_projects`
- 竞品监控: `behance.list.user_projects`
