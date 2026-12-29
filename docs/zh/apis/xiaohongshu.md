# 小红书 API

> 笔记、博主和大家在搜什么。

网页版：https://okdata.online/zh/apis/xiaohongshu/

45 个接口，每次 $0.012 到 $0.19。地区：中国大陆。不需要小红书账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) | `xiaohongshu.search.notes` | Post[] | $0.045/次 · 每页约 20 篇笔记 |
| [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) | `xiaohongshu.get.note` | Post | $0.045/次 |
| [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) | `xiaohongshu.list.note_comments` | Comment[] | $0.06/次 · 每页约 10 条评论 |
| [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) | `xiaohongshu.get.user` | Account | $0.022/次 |
| [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) | `xiaohongshu.list.user_notes` | Post[] | $0.035/次 · 每页约 20 篇笔记 |
| [小红书热点话题](https://okdata.online/zh/apis/xiaohongshu/trends/list/) | `xiaohongshu.list.trends` | Trend[] | $0.035/次 · 每页约 20 条榜单 |
| [小红书蒲公英达人搜索](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/search/) | `xiaohongshu.search.pgy_creators` | Creator[] | $0.045/次 · 每页约 20 位达人 |
| [小红书蒲公英达人详情](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/get/) | `xiaohongshu.get.pgy_creator` | Creator | $0.045/次 |
| [小红书商城商品搜索](https://okdata.online/zh/apis/xiaohongshu/shop/products/search/) | `xiaohongshu.search.shop_products` | Product[] | $0.022/次 · 每页约 20 个商品 |
| [小红书商城商品评价](https://okdata.online/zh/apis/xiaohongshu/shop/products/reviews/list/) | `xiaohongshu.list.shop_product_reviews` | Review[] | $0.022/次 · 每页约 20 条评价 |
| [小红书图片搜索](https://okdata.online/zh/apis/xiaohongshu/images/search/) | `xiaohongshu.search.images` | Post[] | $0.022/次 · 每页约 20 条帖子 |
| [小红书评论回复](https://okdata.online/zh/apis/xiaohongshu/comments/replies/list/) | `xiaohongshu.list.comment_replies` | Comment[] | $0.035/次 · 每页约 5 条评论 |
| [小红书话题笔记](https://okdata.online/zh/apis/xiaohongshu/topics/notes/list/) | `xiaohongshu.list.topic_notes` | Post[] | $0.035/次 · 每页约 10 篇笔记 |
| [小红书话题详情](https://okdata.online/zh/apis/xiaohongshu/topics/get/) | `xiaohongshu.get.topic` | Topic | $0.022/次 |
| [小红书账号搜索](https://okdata.online/zh/apis/xiaohongshu/users/search/) | `xiaohongshu.search.users` | Account[] | $0.035/次 · 每页约 20 个账号 |
| [小红书商城商品详情](https://okdata.online/zh/apis/xiaohongshu/shop/products/get/) | `xiaohongshu.get.shop_product` | Product | $0.022/次 |
| [小红书搜索联想词](https://okdata.online/zh/apis/xiaohongshu/keywords/related/) | `xiaohongshu.related.keywords` | KeywordRelated[] | $0.022/次 · 每页约 10 条结果 |
| [小红书视频笔记详情（视频地址）](https://okdata.online/zh/apis/xiaohongshu/videos/get/) | `xiaohongshu.get.video` | Post | $0.06/次 |
| [小红书蒲公英关键词搜索指数](https://okdata.online/zh/apis/xiaohongshu/pgy/keywords/history/) | `xiaohongshu.history.pgy_keyword` | KeywordHistory | $0.045/次 |
| [小红书蒲公英关联词](https://okdata.online/zh/apis/xiaohongshu/pgy/keywords/related/) | `xiaohongshu.related.pgy_keywords` | KeywordRelated[] | $0.045/次 · 每页约 98 条结果 |
| [小红书蒲公英达人粉丝画像](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/audience/get/) | `xiaohongshu.get.pgy_creator_audience` | Audience | $0.045/次 |
| [小红书蒲公英达人数据表现](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/metrics/) | `xiaohongshu.metrics.pgy_creator` | PgyCreatorMetrics | $0.045/次 |
| [小红书蒲公英达人笔记](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/notes/list/) | `xiaohongshu.list.pgy_creator_notes` | PgyCreatorPost[] | $0.075/次 · 每页约 8 篇笔记 |
| [小红书蒲公英达人粉丝趋势](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/followers/history/) | `xiaohongshu.history.pgy_creator_follower` | FollowerHistory | $0.045/次 |
| [小红书蒲公英相似达人](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/related/) | `xiaohongshu.related.pgy_creators` | Creator[] | $0.045/次 · 每页约 4 位达人 |
| [小红书蒲公英内容广场热门笔记](https://okdata.online/zh/apis/xiaohongshu/pgy/notes/trending/) | `xiaohongshu.trending.pgy_notes` | Post[] | $0.045/次 · 每页约 34 篇笔记 |
| [小红书蒲公英达人合作成本概览](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/costs/metrics/) | `xiaohongshu.metrics.pgy_creator_cost` | PgyCreatorCosts | $0.045/次 |
| [小红书蒲公英达人粉丝概览](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/followers/metrics/) | `xiaohongshu.metrics.pgy_creator_follower` | PgyCreatorFollowers | $0.045/次 |
| [小红书蒲公英达人核心数据趋势](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/costs/history/) | `xiaohongshu.history.pgy_creator_cost` | PgyCreatorCostHistory | $0.045/次 |
| [小红书蒲公英笔记数据](https://okdata.online/zh/apis/xiaohongshu/pgy/notes/get/) | `xiaohongshu.get.pgy_note` | PgyNote | $0.045/次 |
| [小红书低粉爆文榜](https://okdata.online/zh/apis/xiaohongshu/notes/breakouts/list/) | `xiaohongshu.notes.breakouts.list` | Post[] | $0.016/次 · 每页约 50 条帖子 |
| [小红书视频转文字](https://okdata.online/zh/apis/xiaohongshu/videos/transcript/get/) | `xiaohongshu.get.video_transcript` | Transcript | $0.095/次 |
| [小红书图文笔记图片取文字](https://okdata.online/zh/apis/xiaohongshu/notes/text/get/) | `xiaohongshu.notes.text.get` | MediaText | $0.075/次 |
| [小红书视频画面文字](https://okdata.online/zh/apis/xiaohongshu/videos/screen_text/get/) | `xiaohongshu.videos.screen_text.get` | MediaText | $0.06/次 |
| [小红书图文笔记图片地址](https://okdata.online/zh/apis/xiaohongshu/notes/media/get/) | `xiaohongshu.get.note_media` | PostMedia | $0.06/次 |
| [小红书视频笔记文件地址](https://okdata.online/zh/apis/xiaohongshu/videos/media/get/) | `xiaohongshu.get.video_media` | PostMedia | $0.06/次 |
| [小红书首页推荐](https://okdata.online/zh/apis/xiaohongshu/home/notes/list/) | `xiaohongshu.list.home_notes` | Post[] | $0.022/次 · 每页约 20 篇笔记 |
| [小红书蒲公英直播带货博主](https://okdata.online/zh/apis/xiaohongshu/pgy/live_creators/search/) | `xiaohongshu.search.pgy_live_creators` | Creator[] | $0.045/次 · 每页约 20 位达人 |
| [小红书问点点 AI 回答](https://okdata.online/zh/apis/xiaohongshu/ai_answers/get/) | `xiaohongshu.get.ai_answer` | Serp | $0.19/次 |
| [小红书热门账号榜](https://okdata.online/zh/apis/xiaohongshu/users/trending/) | `xiaohongshu.trending.users` | Account[] | $0.022/次 · 每页约 50 个账号 |
| [小红书创作灵感](https://okdata.online/zh/apis/xiaohongshu/inspirations/list/) | `xiaohongshu.list.inspirations` | Topic[] | $0.022/次 · 每页约 30 条结果 |
| [小红书商城相关商品](https://okdata.online/zh/apis/xiaohongshu/shop/products/related/) | `xiaohongshu.related.shop_products` | Product[] | $0.022/次 · 每页约 20 个商品 |
| [小红书商城商品评价概览](https://okdata.online/zh/apis/xiaohongshu/shop/products/review_summary/get/) | `xiaohongshu.get.shop_product_review_summary` | ReviewSummary | $0.022/次 |
| [小红书蒲公英笔记组件](https://okdata.online/zh/apis/xiaohongshu/pgy/notes/components/get/) | `xiaohongshu.get.pgy_note_components` | PgyNoteComponents | $0.045/次 |
| [小红书热搜榜](https://okdata.online/zh/apis/xiaohongshu/hot_searches/list/) | `xiaohongshu.list.hot_searches` | Trend[] | $0.012/次 · 每页约 20 条榜单 |

## 适合做什么

- 内容调研: `xiaohongshu.search.notes`, `xiaohongshu.get.note`, `xiaohongshu.search.images`, `xiaohongshu.list.topic_notes`, `xiaohongshu.related.keywords`, `xiaohongshu.get.video`, `xiaohongshu.history.pgy_keyword`, `xiaohongshu.related.pgy_keywords`, `xiaohongshu.trending.pgy_notes`, `xiaohongshu.notes.breakouts.list`, `xiaohongshu.get.video_transcript`, `xiaohongshu.notes.text.get`, `xiaohongshu.videos.screen_text.get`, `xiaohongshu.get.note_media`, `xiaohongshu.get.video_media`, `xiaohongshu.list.home_notes`, `xiaohongshu.list.inspirations`
- 口碑分析: `xiaohongshu.search.notes`, `xiaohongshu.list.note_comments`, `xiaohongshu.list.shop_product_reviews`, `xiaohongshu.list.comment_replies`, `xiaohongshu.get.shop_product_review_summary`
- 竞品监控: `xiaohongshu.search.notes`, `xiaohongshu.get.note`, `xiaohongshu.get.user`, `xiaohongshu.list.user_notes`, `xiaohongshu.search.shop_products`, `xiaohongshu.search.users`, `xiaohongshu.get.shop_product`, `xiaohongshu.list.pgy_creator_notes`, `xiaohongshu.get.pgy_note`, `xiaohongshu.related.shop_products`, `xiaohongshu.get.pgy_note_components`
- 找博主: `xiaohongshu.get.user`, `xiaohongshu.list.user_notes`, `xiaohongshu.search.pgy_creators`, `xiaohongshu.get.pgy_creator`, `xiaohongshu.search.users`, `xiaohongshu.get.pgy_creator_audience`, `xiaohongshu.metrics.pgy_creator`, `xiaohongshu.list.pgy_creator_notes`, `xiaohongshu.history.pgy_creator_follower`, `xiaohongshu.related.pgy_creators`, `xiaohongshu.metrics.pgy_creator_cost`, `xiaohongshu.metrics.pgy_creator_follower`, `xiaohongshu.history.pgy_creator_cost`, `xiaohongshu.get.pgy_note`, `xiaohongshu.search.pgy_live_creators`, `xiaohongshu.trending.users`
- 热点研究: `xiaohongshu.list.trends`, `xiaohongshu.search.images`, `xiaohongshu.list.topic_notes`, `xiaohongshu.get.topic`, `xiaohongshu.related.keywords`, `xiaohongshu.history.pgy_keyword`, `xiaohongshu.related.pgy_keywords`, `xiaohongshu.trending.pgy_notes`, `xiaohongshu.notes.breakouts.list`, `xiaohongshu.list.home_notes`, `xiaohongshu.get.ai_answer`, `xiaohongshu.trending.users`, `xiaohongshu.list.inspirations`, `xiaohongshu.list.hot_searches`
- 选品定价: `xiaohongshu.search.shop_products`, `xiaohongshu.list.shop_product_reviews`, `xiaohongshu.get.shop_product`, `xiaohongshu.related.shop_products`, `xiaohongshu.get.shop_product_review_summary`
- 视频转文字: `xiaohongshu.get.video`, `xiaohongshu.get.video_transcript`, `xiaohongshu.notes.text.get`, `xiaohongshu.videos.screen_text.get`
- AI 搜索露出: `xiaohongshu.get.ai_answer`
- 广告情报: `xiaohongshu.get.pgy_note_components`
