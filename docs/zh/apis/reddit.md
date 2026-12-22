# Reddit API

> 帖子、评论、社区、用户和正在热的内容。

网页版：https://okdata.online/zh/apis/reddit/

19 个接口，每次 $0.0025 到 $0.005。地区：海外。不需要Reddit账号或 Cookie。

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
| [Reddit 评论回复](https://okdata.online/zh/apis/reddit/comments/replies/list/) | `reddit.list.comment_replies` | Comment[] | $0.0025/次 · 每页约 10 条评论 |
| [Reddit 新闻和游戏频道](https://okdata.online/zh/apis/reddit/feeds/posts/list/) | `reddit.list.feed_posts` | Post[] | $0.0025/次 · 每页约 25 条帖子 |
| [Reddit 社区置顶帖](https://okdata.online/zh/apis/reddit/subreddits/highlights/list/) | `reddit.list.subreddit_highlights` | Post[] | $0.0025/次 · 每页约 4 条帖子 |
| [Reddit 探索分类](https://okdata.online/zh/apis/reddit/topics/list/) | `reddit.list.topics` | Topic[] | $0.0025/次 · 每页约 26 条结果 |
| [Reddit 分类下的社区](https://okdata.online/zh/apis/reddit/topics/subreddits/list/) | `reddit.list.topic_subreddits` | Account[] | $0.0025/次 · 每页约 100 个账号 |
| [Reddit 搜索联想词](https://okdata.online/zh/apis/reddit/suggestions/list/) | `reddit.list.suggestions` | Trend[] | $0.0025/次 · 每页约 5 条榜单 |

## 适合做什么

- 口碑分析: `reddit.search.posts`, `reddit.list.post_comments`, `reddit.search.subreddit_posts`, `reddit.list.user_comments`, `reddit.list.comment_replies`
- 内容调研: `reddit.search.posts`, `reddit.get.post`, `reddit.list.subreddit_posts`, `reddit.get.subreddit`, `reddit.get.post_transcript`, `reddit.search.subreddit_posts`, `reddit.list.feed_posts`, `reddit.list.subreddit_highlights`
- 竞品监控: `reddit.get.post`, `reddit.list.subreddit_posts`, `reddit.get.subreddit`, `reddit.get.user`, `reddit.list.user_posts`, `reddit.list.subreddit_highlights`
- 热点研究: `reddit.popular.posts.list`, `reddit.list.trends`, `reddit.list.feed_posts`, `reddit.list.topics`, `reddit.list.topic_subreddits`, `reddit.list.suggestions`
- 找博主: `reddit.get.user`, `reddit.list.user_subreddits`, `reddit.list.topic_subreddits`
- 视频转文字: `reddit.get.post_transcript`
