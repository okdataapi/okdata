# Threads API

> 按关键词搜热门帖子、单条帖子、账号最新帖子和帖子下的回复。

网页版：https://okdata.online/zh/apis/threads/

13 个接口，每次 $0.0025 到 $0.005。地区：海外。不需要Threads账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Threads 帖子搜索](https://okdata.online/zh/apis/threads/posts/search/) | `threads.search.posts` | Post[] | $0.005/次 · 每页约 20 条帖子 |
| [Threads 帖子详情](https://okdata.online/zh/apis/threads/posts/get/) | `threads.get.post` | Post | $0.005/次 |
| [Threads 账号帖子](https://okdata.online/zh/apis/threads/users/posts/list/) | `threads.list.user_posts` | Post[] | $0.005/次 · 每页约 25 条帖子 |
| [Threads 帖子回复](https://okdata.online/zh/apis/threads/posts/comments/list/) | `threads.posts.comments.list` | Comment[] | $0.005/次 · 每页约 20 条评论 |
| [Threads 账号资料](https://okdata.online/zh/apis/threads/users/get/) | `threads.get.user` | Account | $0.005/次 |
| [Threads 账号搜索](https://okdata.online/zh/apis/threads/users/search/) | `threads.search.users` | Account[] | $0.005/次 · 每页约 20 个账号 |
| [Threads 热门话题](https://okdata.online/zh/apis/threads/trends/list/) | `threads.trends.list` | Trend[] | $0.0025/次 · 每页约 15 条榜单 |
| [Threads 话题帖子](https://okdata.online/zh/apis/threads/topics/posts/list/) | `threads.topics.posts.list` | Post[] | $0.0025/次 · 每页约 10 条帖子 |
| [Threads 账号互动数据](https://okdata.online/zh/apis/threads/users/metrics/) | `threads.metrics.user` | Account | $0.0025/次 |
| [Threads 社区](https://okdata.online/zh/apis/threads/communities/list/) | `threads.list.communities` | Account[] | $0.0025/次 · 每页约 20 个账号 |
| [Threads 推荐帖子](https://okdata.online/zh/apis/threads/posts/recommended/list/) | `threads.list.recommended_posts` | Post[] | $0.0025/次 · 每页约 10 条帖子 |
| [Threads 账号转发](https://okdata.online/zh/apis/threads/users/reposts/list/) | `threads.list.user_reposts` | Post[] | $0.0025/次 · 每页约 10 条帖子 |
| [Threads 账号回复](https://okdata.online/zh/apis/threads/users/replies/list/) | `threads.list.user_replies` | Post[] | $0.0025/次 · 每页约 10 条帖子 |

## 适合做什么

- 内容调研: `threads.search.posts`, `threads.get.post`, `threads.list.user_posts`, `threads.topics.posts.list`, `threads.list.communities`, `threads.list.recommended_posts`, `threads.list.user_reposts`, `threads.list.user_replies`
- 热点研究: `threads.search.posts`, `threads.trends.list`, `threads.topics.posts.list`, `threads.list.communities`, `threads.list.recommended_posts`
- 竞品监控: `threads.get.post`, `threads.list.user_posts`, `threads.get.user`, `threads.metrics.user`, `threads.list.user_reposts`, `threads.list.user_replies`
- 口碑分析: `threads.posts.comments.list`
- 找博主: `threads.get.user`, `threads.search.users`, `threads.metrics.user`
