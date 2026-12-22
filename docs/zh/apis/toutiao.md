# 今日头条 API

> 头条文章全文、视频、评论和头条号资料。

网页版：https://okdata.online/zh/apis/toutiao/

12 个接口，每次 $0.0025 到 $0.06。地区：中国大陆。不需要今日头条账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [星图头条创作者搜索](https://okdata.online/zh/apis/toutiao/xingtu/creators/search/) | `toutiao.search.xingtu_creators` | Creator[] | $0.0035/次 · 每页约 20 位达人 |
| [头条文章详情](https://okdata.online/zh/apis/toutiao/articles/get/) | `toutiao.articles.get` | Post | $0.0025/次 |
| [头条视频详情](https://okdata.online/zh/apis/toutiao/videos/get/) | `toutiao.videos.get` | Post | $0.0025/次 |
| [头条评论](https://okdata.online/zh/apis/toutiao/posts/comments/list/) | `toutiao.posts.comments.list` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [头条号资料](https://okdata.online/zh/apis/toutiao/users/get/) | `toutiao.users.get` | Account | $0.0025/次 |
| [头条热榜](https://okdata.online/zh/apis/toutiao/trends/list/) | `toutiao.trends.list` | Trend[] | $0.0025/次 · 每页约 50 条榜单 |
| [今日头条视频转文字](https://okdata.online/zh/apis/toutiao/videos/transcript/get/) | `toutiao.videos.transcript.get` | Transcript | $0.06/次 |
| [头条评论回复](https://okdata.online/zh/apis/toutiao/comments/replies/list/) | `toutiao.list.comment_replies` | Comment[] | $0.035/次 · 每页约 20 条评论 |
| [今日头条搜索](https://okdata.online/zh/apis/toutiao/posts/search/) | `toutiao.search.posts` | Post[] | $0.022/次 · 每页约 10 条帖子 |
| [头条号搜索](https://okdata.online/zh/apis/toutiao/users/search/) | `toutiao.search.users` | Account[] | $0.022/次 · 每页约 10 个账号 |
| [头条号发布的内容](https://okdata.online/zh/apis/toutiao/users/posts/list/) | `toutiao.list.user_posts` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [头条号内搜索](https://okdata.online/zh/apis/toutiao/users/posts/search/) | `toutiao.search.user_posts` | Post[] | $0.0025/次 · 每页约 20 条帖子 |

## 适合做什么

- 找博主: `toutiao.search.xingtu_creators`, `toutiao.users.get`, `toutiao.search.users`
- 内容调研: `toutiao.articles.get`, `toutiao.videos.get`, `toutiao.videos.transcript.get`, `toutiao.search.posts`, `toutiao.list.user_posts`, `toutiao.search.user_posts`
- 竞品监控: `toutiao.articles.get`, `toutiao.videos.get`, `toutiao.users.get`, `toutiao.search.users`, `toutiao.list.user_posts`, `toutiao.search.user_posts`
- 口碑分析: `toutiao.posts.comments.list`, `toutiao.list.comment_replies`, `toutiao.search.posts`
- 热点研究: `toutiao.trends.list`, `toutiao.search.posts`
- 视频转文字: `toutiao.videos.transcript.get`
