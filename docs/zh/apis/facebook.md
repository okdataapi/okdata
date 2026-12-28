# Facebook API

> 按关键词搜公开帖子，主页的帖子、视频和评价，帖子下的评论和回复，以及 Facebook Answers 问答页。

网页版：https://okdata.online/zh/apis/facebook/

17 个接口，每次 $0.0025 到 $0.075。地区：海外。不需要Facebook账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Facebook 帖子搜索](https://okdata.online/zh/apis/facebook/posts/search/) | `facebook.posts.search` | Post[] | $0.075/次 · 每页约 10 条帖子 |
| [Facebook 主页 ID 查询](https://okdata.online/zh/apis/facebook/pages/get/) | `facebook.get.page` | Account | $0.075/次 |
| [Facebook 主页帖子](https://okdata.online/zh/apis/facebook/pages/posts/list/) | `facebook.list.page_posts` | Post[] | $0.075/次 · 每页约 3 条帖子 |
| [Facebook 帖子评论](https://okdata.online/zh/apis/facebook/posts/comments/list/) | `facebook.list.post_comments` | Comment[] | $0.075/次 · 每页约 10 条评论 |
| [Facebook 视频字幕](https://okdata.online/zh/apis/facebook/videos/transcript/get/) | `facebook.videos.transcript.get` | Transcript | $0.005/次 |
| [Facebook 小组帖子](https://okdata.online/zh/apis/facebook/groups/posts/list/) | `facebook.list.group_posts` | Post[] | $0.005/次 · 每页约 5 条帖子 |
| [Facebook 主页 Reels](https://okdata.online/zh/apis/facebook/pages/reels/list/) | `facebook.list.page_reels` | Post[] | $0.005/次 · 每页约 10 条帖子 |
| [Facebook 帖子详情](https://okdata.online/zh/apis/facebook/posts/get/) | `facebook.get.post` | Post | $0.005/次 |
| [Facebook 公共主页搜索](https://okdata.online/zh/apis/facebook/pages/search/) | `facebook.search.pages` | Account[] | $0.0035/次 · 每页约 10 个账号 |
| [Facebook Marketplace 商品搜索](https://okdata.online/zh/apis/facebook/marketplace/items/search/) | `facebook.search.marketplace_items` | Product[] | $0.0035/次 · 每页约 20 个商品 |
| [Facebook Marketplace 商品详情](https://okdata.online/zh/apis/facebook/marketplace/items/get/) | `facebook.get.marketplace_item` | Product | $0.0025/次 |
| [Facebook 活动详情](https://okdata.online/zh/apis/facebook/events/get/) | `facebook.get.event` | Event | $0.0025/次 |
| [Facebook 活动搜索](https://okdata.online/zh/apis/facebook/events/search/) | `facebook.search.events` | Event[] | $0.0025/次 · 每页约 10 条结果 |
| [Facebook 主页活动](https://okdata.online/zh/apis/facebook/pages/events/list/) | `facebook.list.page_events` | Event[] | $0.0025/次 · 每页约 8 条结果 |
| [Facebook 主页评价](https://okdata.online/zh/apis/facebook/pages/reviews/list/) | `facebook.list.page_reviews` | Review[] | $0.0035/次 · 每页约 20 条评价 |
| [Facebook Answers 问答页](https://okdata.online/zh/apis/facebook/answers/get/) | `facebook.get.answer` | Serp | $0.005/次 |
| [Facebook 主页视频](https://okdata.online/zh/apis/facebook/pages/videos/list/) | `facebook.list.page_videos` | Post[] | $0.005/次 · 每页约 10 条视频 |

## 适合做什么

- 内容调研: `facebook.posts.search`, `facebook.list.page_posts`, `facebook.videos.transcript.get`, `facebook.list.group_posts`, `facebook.list.page_reels`, `facebook.get.post`, `facebook.get.event`, `facebook.search.events`, `facebook.list.page_events`, `facebook.get.answer`, `facebook.list.page_videos`
- 口碑分析: `facebook.posts.search`, `facebook.list.post_comments`, `facebook.list.group_posts`, `facebook.list.page_reviews`, `facebook.get.answer`
- 竞品监控: `facebook.get.page`, `facebook.list.page_posts`, `facebook.list.page_reels`, `facebook.get.post`, `facebook.search.pages`, `facebook.get.event`, `facebook.search.events`, `facebook.list.page_events`, `facebook.list.page_reviews`, `facebook.list.page_videos`
- 视频转文字: `facebook.videos.transcript.get`
- 找博主: `facebook.search.pages`
- 选品定价: `facebook.search.marketplace_items`, `facebook.get.marketplace_item`
