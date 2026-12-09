# Facebook API

> 按关键词搜公开帖子、主页帖子，以及帖子下的评论和回复。

网页版：https://okdata.online/zh/apis/facebook/

6 个接口，每次 $0.004 到 $0.058。地区：海外。不需要Facebook账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Facebook 帖子搜索](https://okdata.online/zh/apis/facebook/posts/search/) | `facebook.posts.search` | Post[] | $0.058/次 · 每页约 10 条帖子 |
| [Facebook 主页 ID 查询](https://okdata.online/zh/apis/facebook/pages/get/) | `facebook.pages.get` | Account | $0.058/次 |
| [Facebook 主页帖子](https://okdata.online/zh/apis/facebook/pages/posts/list/) | `facebook.pages.posts.list` | Post[] | $0.058/次 · 每页约 3 条帖子 |
| [Facebook 帖子评论](https://okdata.online/zh/apis/facebook/posts/comments/list/) | `facebook.posts.comments.list` | Comment[] | $0.058/次 · 每页约 10 条评论 |
| [Facebook 评论回复](https://okdata.online/zh/apis/facebook/comments/replies/list/) | `facebook.comments.replies.list` | Comment[] | $0.058/次 · 每页约 10 条评论 |
| [Facebook 视频字幕](https://okdata.online/zh/apis/facebook/videos/transcript/get/) | `facebook.videos.transcript.get` | Transcript | $0.004/次 |

## 适合做什么

- 内容调研: `facebook.posts.search`, `facebook.pages.posts.list`, `facebook.videos.transcript.get`
- 口碑分析: `facebook.posts.search`, `facebook.posts.comments.list`, `facebook.comments.replies.list`
- 竞品监控: `facebook.pages.get`, `facebook.pages.posts.list`
- 视频转文字: `facebook.videos.transcript.get`
