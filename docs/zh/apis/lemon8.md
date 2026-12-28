# Lemon8 API

> TikTok 母公司的生活方式种草 App：帖子搜索、带浏览和收藏数的帖子、评论、账号信息和热搜。

网页版：https://okdata.online/zh/apis/lemon8/

6 个接口，每次 $0.0025 到 $0.005。地区：海外。不需要Lemon8账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Lemon8 帖子搜索](https://okdata.online/zh/apis/lemon8/posts/search/) | `lemon8.posts.search` | Post[] | $0.0025/次 · 每页约 8 条帖子 |
| [Lemon8 帖子详情](https://okdata.online/zh/apis/lemon8/posts/get/) | `lemon8.posts.get` | Post | $0.0025/次 |
| [Lemon8 帖子评论](https://okdata.online/zh/apis/lemon8/posts/comments/list/) | `lemon8.posts.comments.list` | Comment[] | $0.005/次 · 每页约 20 条评论 |
| [Lemon8 热搜](https://okdata.online/zh/apis/lemon8/trends/list/) | `lemon8.trends.list` | Trend[] | $0.0025/次 · 每页约 10 条榜单 |
| [Lemon8 话题](https://okdata.online/zh/apis/lemon8/topics/get/) | `lemon8.topics.get` | Topic | $0.0025/次 |
| [Lemon8 账号信息](https://okdata.online/zh/apis/lemon8/users/get/) | `lemon8.get.user` | Account | $0.0025/次 |

## 适合做什么

- 内容调研: `lemon8.posts.search`, `lemon8.posts.get`
- 热点研究: `lemon8.posts.search`, `lemon8.trends.list`, `lemon8.topics.get`
- 竞品监控: `lemon8.posts.get`
- 口碑分析: `lemon8.posts.comments.list`
- 找博主: `lemon8.get.user`
