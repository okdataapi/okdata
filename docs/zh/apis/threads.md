# Threads API

> 按关键词搜热门帖子、单条帖子、账号最新帖子和帖子下的回复。

网页版：https://okdata.online/zh/apis/threads/

8 个接口，每次 $0.0013 到 $0.004。地区：海外。不需要Threads账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Threads 帖子搜索](https://okdata.online/zh/apis/threads/posts/search/) | `threads.posts.search` | Post[] | $0.004/次 · 每页约 20 条帖子 |
| [Threads 帖子详情](https://okdata.online/zh/apis/threads/posts/get/) | `threads.posts.get` | Post | $0.004/次 |
| [Threads 账号帖子](https://okdata.online/zh/apis/threads/users/posts/list/) | `threads.users.posts.list` | Post[] | $0.004/次 · 每页约 25 条帖子 |
| [Threads 帖子回复](https://okdata.online/zh/apis/threads/posts/comments/list/) | `threads.posts.comments.list` | Comment[] | $0.004/次 · 每页约 20 条评论 |
| [Threads 账号资料](https://okdata.online/zh/apis/threads/users/get/) | `threads.users.get` | Account | $0.004/次 |
| [Threads 账号搜索](https://okdata.online/zh/apis/threads/users/search/) | `threads.users.search` | Account[] | $0.004/次 · 每页约 20 个账号 |
| [Threads 热门话题](https://okdata.online/zh/apis/threads/trends/list/) | `threads.trends.list` | Trend[] | $0.0013/次 · 每页约 15 条榜单 |
| [Threads 话题帖子](https://okdata.online/zh/apis/threads/topics/posts/list/) | `threads.topics.posts.list` | Post[] | $0.0013/次 · 每页约 10 条帖子 |

## 适合做什么

- 内容调研: `threads.posts.search`, `threads.posts.get`, `threads.users.posts.list`, `threads.topics.posts.list`
- 热点研究: `threads.posts.search`, `threads.trends.list`, `threads.topics.posts.list`
- 竞品监控: `threads.posts.get`, `threads.users.posts.list`, `threads.users.get`
- 口碑分析: `threads.posts.comments.list`
- 找博主: `threads.users.get`, `threads.users.search`
