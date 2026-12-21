# GitHub API

> 公开代码仓库：仓库详情、账号的仓库、热门仓库、Issue 和 Pull Request、Issue 搜索和评论。

网页版：https://okdata.online/zh/apis/github/

6 个接口，每次 $0.0025 到 $0.005。地区：海外。不需要GitHub账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [GitHub 仓库详情](https://okdata.online/zh/apis/github/repos/get/) | `github.repos.get` | Post | $0.0025/次 |
| [GitHub 账号的仓库](https://okdata.online/zh/apis/github/users/repos/list/) | `github.users.repos.list` | Post[] | $0.0025/次 · 每页约 30 条帖子 |
| [GitHub 热门仓库](https://okdata.online/zh/apis/github/repos/trending/) | `github.repos.trending` | Post[] | $0.0025/次 · 每页约 25 条帖子 |
| [GitHub 仓库的 Issue 和 PR](https://okdata.online/zh/apis/github/repos/issues/list/) | `github.repos.issues.list` | Post[] | $0.0025/次 · 每页约 30 条帖子 |
| [GitHub Issue 搜索](https://okdata.online/zh/apis/github/issues/search/) | `github.issues.search` | Post[] | $0.005/次 · 每页约 30 条帖子 |
| [GitHub Issue 评论](https://okdata.online/zh/apis/github/issues/comments/list/) | `github.issues.comments.list` | Comment[] | $0.0025/次 · 每页约 30 条评论 |

## 适合做什么

- 竞品监控: `github.repos.get`, `github.users.repos.list`, `github.repos.issues.list`
- 选品定价: `github.repos.get`, `github.users.repos.list`, `github.repos.trending`
- 热点研究: `github.repos.trending`
- 口碑分析: `github.repos.issues.list`, `github.issues.search`, `github.issues.comments.list`
- 内容调研: `github.issues.search`
