# X（推特） API

> 帖子、账号、搜索和趋势，以及热门账号榜和一周浏览量最高的帖子榜。

网页版：https://okdata.online/zh/apis/x/

22 个接口，每次 $0.00033 到 $0.06。地区：海外。不需要X（推特）账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [X 帖子详情](https://okdata.online/zh/apis/x/posts/get/) | `x.get.post` | Post | $0.0025/次 |
| [X 帖子搜索](https://okdata.online/zh/apis/x/posts/search/) | `x.search.posts` | Post[] | $0.006/次 · 每页约 20 条帖子 |
| [X 账号信息](https://okdata.online/zh/apis/x/users/get/) | `x.get.user` | Account | $0.0025/条 · 每次最多 $0.25 |
| [X 账号帖子列表](https://okdata.online/zh/apis/x/users/posts/list/) | `x.list.user_posts` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [X 帖子回复](https://okdata.online/zh/apis/x/posts/replies/list/) | `x.list.post_replies` | Post[] | $0.0035/次 · 每页约 35 条帖子 |
| [X 帖子引用](https://okdata.online/zh/apis/x/posts/quotes/list/) | `x.list.post_quotes` | Post[] | $0.00033/条 · 每次最多 $0.0066 |
| [X 长文](https://okdata.online/zh/apis/x/posts/article/get/) | `x.get.post_article` | Post | $0.0025/次 |
| [X 对话串](https://okdata.online/zh/apis/x/threads/posts/list/) | `x.list.thread_posts` | Post[] | $0.005/次 · 每页约 100 条帖子 |
| [X 账号搜索](https://okdata.online/zh/apis/x/users/search/) | `x.search.users` | Account[] | $0.00044/条 · 每次最多 $0.0088 |
| [X 账号被提及](https://okdata.online/zh/apis/x/users/mentions/list/) | `x.list.user_mentions` | Post[] | $0.00033/条 · 每次最多 $0.0066 |
| [X 列表帖子](https://okdata.online/zh/apis/x/lists/posts/list/) | `x.list.list_posts` | Post[] | $0.0035/次 · 每页约 100 条帖子 |
| [X 社群资料](https://okdata.online/zh/apis/x/communities/get/) | `x.get.community` | Community | $0.0025/次 |
| [X 社群帖子](https://okdata.online/zh/apis/x/communities/posts/list/) | `x.list.community_posts` | Post[] | $0.00033/条 · 每次最多 $0.0066 |
| [X 社群搜索](https://okdata.online/zh/apis/x/communities/search/) | `x.search.communities` | Community[] | $0.0025/次 · 每页约 20 条结果 |
| [X 账号转发](https://okdata.online/zh/apis/x/users/reposts/list/) | `x.list.user_reposts` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [X 账号直播状态](https://okdata.online/zh/apis/x/live/users/get/) | `x.get.user_live` | LiveRoom | $0.0025/次 |
| [X 视频转文字](https://okdata.online/zh/apis/x/posts/transcript/get/) | `x.get.post_transcript` | Transcript | $0.06/次 |
| [X 账号媒体帖子](https://okdata.online/zh/apis/x/users/media/list/) | `x.users.media.list` | Post[] | $0.0035/次 · 每页约 20 条帖子 |
| [X 账号回复](https://okdata.online/zh/apis/x/users/replies/list/) | `x.users.replies.list` | Post[] | $0.0035/次 · 每页约 20 条帖子 |
| [X 列表资料](https://okdata.online/zh/apis/x/lists/get/) | `x.get.list` | Community | $0.035/次 |
| [X 热门账号榜](https://okdata.online/zh/apis/x/users/trending/) | `x.trending.users` | Account[] | $0.022/次 · 每页约 20 个账号 |
| [X 一周浏览量榜](https://okdata.online/zh/apis/x/posts/trending/) | `x.trending.posts` | Post[] | $0.0035/次 · 每页约 20 条帖子 |

## 适合做什么

- 竞品监控: `x.get.post`, `x.get.user`, `x.list.user_posts`, `x.search.users`, `x.list.user_mentions`, `x.list.list_posts`, `x.list.user_reposts`, `x.get.user_live`, `x.users.media.list`, `x.users.replies.list`, `x.get.list`
- 内容调研: `x.get.post`, `x.get.post_article`, `x.list.thread_posts`, `x.get.community`, `x.list.community_posts`, `x.search.communities`, `x.list.user_reposts`, `x.get.post_transcript`, `x.users.media.list`, `x.get.list`, `x.trending.posts`
- 口碑分析: `x.search.posts`, `x.list.post_replies`, `x.list.post_quotes`, `x.list.user_mentions`, `x.list.community_posts`, `x.users.replies.list`
- 热点研究: `x.search.posts`, `x.trending.users`, `x.trending.posts`
- 找博主: `x.get.user`, `x.search.users`, `x.search.communities`, `x.trending.users`
- 视频转文字: `x.get.post_transcript`
