# Reddit API

> 帖子、评论、社区、用户和正在热的内容。

网页版：https://okdata.online/zh/apis/reddit/

13 个接口，每次 $0.0025 到 $0.005。地区：海外。不需要Reddit账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Reddit 帖子搜索](https://okdata.online/zh/apis/reddit/posts/search/) | `reddit.search.posts` | Post[] | $0.005/次 · 每页约 25 条帖子 |
| [Reddit 帖子详情](https://okdata.online/zh/apis/reddit/posts/get/) | `reddit.get.post` | Post | $0.0025/次 |
| [Reddit 帖子评论](https://okdata.online/zh/apis/reddit/posts/comments/list/) | `reddit.list.post_comments` | Comment[] | $0.0025/次 · 每页约 10 条评论 |
| [Reddit 热门帖子](https://okdata.online/zh/apis/reddit/popular/posts/list/) | `reddit.popular.posts.list` | Post[] | $0.0025/次 · 每页约 10 条帖子 |
| [Reddit 社区帖子](https://okdata.online/zh/apis/reddit/subreddits/posts/list/) | `reddit.list.subreddit_posts` | Post[] | $0.005/次 · 每页约 25 条帖子 |
| [Reddit 社区资料](https://okdata.online/zh/apis/reddit/subreddits/get/) | `reddit.get.subreddit` | Account | $0.0025/次 |
| [Reddit 趋势搜索](https://okdata.online/zh/apis/reddit/trends/list/) | `reddit.list.trends` | Trend[] | $0.0025/次 · 每页约 6 条榜单 |
| [Reddit 用户资料](https://okdata.online/zh/apis/reddit/users/get/) | `reddit.get.user` | Account | $0.0025/次 |
| [Reddit 用户帖子](https://okdata.online/zh/apis/reddit/users/posts/list/) | `reddit.list.user_posts` | Post[] | $0.0025/次 · 每页约 25 条帖子 |
| [Reddit 用户活跃社区](https://okdata.online/zh/apis/reddit/users/subreddits/list/) | `reddit.list.user_subreddits` | Account[] | $0.0025/次 · 每页约 30 个账号 |
| [Reddit 视频字幕](https://okdata.online/zh/apis/reddit/posts/transcript/get/) | `reddit.get.post_transcript` | Transcript | $0.005/次 |
| [Reddit 社区内搜索](https://okdata.online/zh/apis/reddit/subreddits/posts/search/) | `reddit.search.subreddit_posts` | Post[] | $0.005/次 · 每页约 10 条帖子 |
| [Reddit 用户评论](https://okdata.online/zh/apis/reddit/users/comments/list/) | `reddit.list.user_comments` | Comment[] | $0.0025/次 · 每页约 25 条评论 |

## 适合做什么

- 口碑分析: `reddit.search.posts`, `reddit.list.post_comments`, `reddit.search.subreddit_posts`, `reddit.list.user_comments`
- 内容调研: `reddit.search.posts`, `reddit.get.post`, `reddit.list.subreddit_posts`, `reddit.get.subreddit`, `reddit.get.post_transcript`, `reddit.search.subreddit_posts`
- 竞品监控: `reddit.get.post`, `reddit.list.subreddit_posts`, `reddit.get.subreddit`, `reddit.get.user`, `reddit.list.user_posts`
- 热点研究: `reddit.popular.posts.list`, `reddit.list.trends`
- 找博主: `reddit.get.user`, `reddit.list.user_subreddits`
- 视频转文字: `reddit.get.post_transcript`
