# 微博 API

> 微博、账号和热搜。

网页版：https://okdata.online/zh/apis/weibo/

18 个接口，每次 $0.002 到 $0.044。地区：中国大陆。不需要微博账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) | `weibo.posts.search` | Post[] | $0.002/次 · 每页约 10 条帖子 |
| [微博热搜](https://okdata.online/zh/apis/weibo/trends/list/) | `weibo.trends.list` | Trend[] | $0.002/次 · 每页约 50 条榜单 |
| [微博账号信息](https://okdata.online/zh/apis/weibo/users/get/) | `weibo.users.get` | Account | $0.002/次 |
| [微博详情](https://okdata.online/zh/apis/weibo/posts/get/) | `weibo.posts.get` | Post | $0.002/次 |
| [微博评论](https://okdata.online/zh/apis/weibo/posts/comments/list/) | `weibo.posts.comments.list` | Comment[] | $0.002/次 · 每页约 20 条评论 |
| [微博评论回复](https://okdata.online/zh/apis/weibo/comments/replies/list/) | `weibo.comments.replies.list` | Comment[] | $0.002/次 · 每页约 20 条评论 |
| [微博点赞用户](https://okdata.online/zh/apis/weibo/posts/likers/list/) | `weibo.posts.likers.list` | Account[] | $0.002/次 · 每页约 50 个账号 |
| [微博用户微博](https://okdata.online/zh/apis/weibo/users/posts/list/) | `weibo.users.posts.list` | Post[] | $0.002/次 · 每页约 20 条帖子 |
| [微博用户粉丝列表](https://okdata.online/zh/apis/weibo/users/followers/list/) | `weibo.users.followers.list` | Account[] | $0.002/次 · 每页约 20 个账号 |
| [微博用户搜索](https://okdata.online/zh/apis/weibo/users/search/) | `weibo.users.search` | Account[] | $0.002/次 · 每页约 20 个账号 |
| [微博用户视频](https://okdata.online/zh/apis/weibo/users/videos/list/) | `weibo.users.videos.list` | Post[] | $0.002/次 · 每页约 20 条视频 |
| [微博视频转文字](https://okdata.online/zh/apis/weibo/videos/transcript/get/) | `weibo.videos.transcript.get` | Transcript | $0.044/次 |
| [微博话题搜索](https://okdata.online/zh/apis/weibo/topics/search/) | `weibo.topics.search` | Topic[] | $0.002/次 · 每页约 20 条结果 |
| [微博转发列表](https://okdata.online/zh/apis/weibo/posts/reposts/list/) | `weibo.posts.reposts.list` | Post[] | $0.002/次 · 每页约 20 条帖子 |
| [微博按时间段搜索](https://okdata.online/zh/apis/weibo/posts/timerange/search/) | `weibo.posts.timerange.search` | Post[] | $0.002/次 · 每页约 10 条帖子 |
| [微博视频/图片文件地址](https://okdata.online/zh/apis/weibo/posts/media/get/) | `weibo.posts.media.get` | PostMedia | $0.002/次 |
| [微博分类热榜](https://okdata.online/zh/apis/weibo/hotspots/list/) | `weibo.hotspots.list` | Trend[] | $0.002/次 · 每页约 50 条榜单 |
| [微博智搜回答](https://okdata.online/zh/apis/weibo/ai_answers/get/) | `weibo.ai_answers.get` | Serp | $0.002/次 |

## 适合做什么

- 口碑分析: `weibo.posts.search`, `weibo.posts.comments.list`, `weibo.comments.replies.list`, `weibo.posts.likers.list`, `weibo.posts.reposts.list`, `weibo.posts.timerange.search`, `weibo.ai_answers.get`
- 热点研究: `weibo.posts.search`, `weibo.trends.list`, `weibo.topics.search`, `weibo.posts.timerange.search`, `weibo.hotspots.list`, `weibo.ai_answers.get`
- 竞品监控: `weibo.users.get`, `weibo.posts.get`, `weibo.users.posts.list`, `weibo.users.followers.list`, `weibo.users.search`, `weibo.users.videos.list`, `weibo.posts.reposts.list`
- 找博主: `weibo.users.get`, `weibo.posts.likers.list`, `weibo.users.followers.list`, `weibo.users.search`
- 内容调研: `weibo.posts.get`, `weibo.users.posts.list`, `weibo.users.videos.list`, `weibo.videos.transcript.get`, `weibo.topics.search`, `weibo.posts.media.get`
- 视频转文字: `weibo.videos.transcript.get`
