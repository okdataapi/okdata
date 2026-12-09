# TikTok API

> 全球的视频、账号、评论和直播。

网页版：https://okdata.online/zh/apis/tiktok/

32 个接口，每次 $0.0013 到 $0.044。地区：海外。不需要TikTok账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) | `tiktok.videos.search` | Post[] | $0.002/次 · 每页约 30 条视频 |
| [TikTok 视频详情](https://okdata.online/zh/apis/tiktok/videos/get/) | `tiktok.videos.get` | Post | $0.002/次 |
| [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/) | `tiktok.videos.comments.list` | Comment[] | $0.002/次 · 每页约 50 条评论 |
| [TikTok 账号信息](https://okdata.online/zh/apis/tiktok/users/get/) | `tiktok.users.get` | Account | $0.002/次 |
| [TikTok 广告库搜索](https://okdata.online/zh/apis/tiktok/ads/search/) | `tiktok.ads.search` | Ad[] | $0.004/次 · 每页约 12 条广告 |
| [TikTok 创意中心热门广告](https://okdata.online/zh/apis/tiktok/creative_center/ads/search/) | `tiktok.creative_center.ads.search` | Ad[] | $0.002/次 · 每页约 20 条广告 |
| [TikTok Shop 商品搜索](https://okdata.online/zh/apis/tiktok/shop/products/search/) | `tiktok.shop.products.search` | Product[] | $0.004/次 · 每页约 20 个商品 |
| [TikTok Shop 商品详情](https://okdata.online/zh/apis/tiktok/shop/products/get/) | `tiktok.shop.products.get` | Product | $0.003/次 |
| [TikTok Shop 商品评价](https://okdata.online/zh/apis/tiktok/shop/products/reviews/list/) | `tiktok.shop.products.reviews.list` | Review[] | $0.004/次 · 每页约 20 条评价 |
| [TikTok 视频字幕](https://okdata.online/zh/apis/tiktok/videos/transcript/get/) | `tiktok.videos.transcript.get` | Transcript | $0.002/次 |
| [TikTok 评论回复](https://okdata.online/zh/apis/tiktok/comments/replies/list/) | `tiktok.comments.replies.list` | Comment[] | $0.002/次 · 每页约 20 条评论 |
| [TikTok 账号搜索](https://okdata.online/zh/apis/tiktok/users/search/) | `tiktok.users.search` | Account[] | $0.002/次 · 每页约 30 个账号 |
| [TikTok 账号作品](https://okdata.online/zh/apis/tiktok/users/videos/list/) | `tiktok.users.videos.list` | Post[] | $0.002/次 · 每页约 10 条视频 |
| [TikTok 创意中心热门广告详情](https://okdata.online/zh/apis/tiktok/creative_center/ads/get/) | `tiktok.creative_center.ads.get` | Ad | $0.002/次 |
| [TikTok Shop 店铺商品](https://okdata.online/zh/apis/tiktok/shop/sellers/products/list/) | `tiktok.shop.sellers.products.list` | Product[] | $0.002/次 · 每页约 20 个商品 |
| [TikTok 账号粉丝列表](https://okdata.online/zh/apis/tiktok/users/followers/list/) | `tiktok.users.followers.list` | Account[] | $0.002/次 · 每页约 20 个账号 |
| [TikTok 话题作品](https://okdata.online/zh/apis/tiktok/hashtags/videos/list/) | `tiktok.hashtags.videos.list` | Post[] | $0.003/次 · 每页约 20 条视频 |
| [TikTok 账号开播状态](https://okdata.online/zh/apis/tiktok/live/users/get/) | `tiktok.live.users.get` | LiveRoom | $0.002/次 |
| [TikTok 直播间商品](https://okdata.online/zh/apis/tiktok/live/rooms/products/list/) | `tiktok.live.rooms.products.list` | Product[] | $0.002/次 · 每页约 15 个商品 |
| [TikTok 直播带货榜](https://okdata.online/zh/apis/tiktok/live/streamers/trending/) | `tiktok.live.streamers.trending` | LiveStreamer[] | $0.002/次 · 每页约 99 条结果 |
| [TikTok Shop 热卖榜](https://okdata.online/zh/apis/tiktok/shop/products/trending/) | `tiktok.shop.products.trending` | Product[] | $0.002/次 · 每页约 20 个商品 |
| [TikTok Shop 类目](https://okdata.online/zh/apis/tiktok/shop/categories/list/) | `tiktok.shop.categories.list` | ProductCategory[] | $0.002/次 · 每页约 300 条结果 |
| [TikTok Shop 类目商品](https://okdata.online/zh/apis/tiktok/shop/categories/products/list/) | `tiktok.shop.categories.products.list` | Product[] | $0.002/次 · 每页约 15 个商品 |
| [TikTok 视频语音转文字](https://okdata.online/zh/apis/tiktok/videos/asr/get/) | `tiktok.videos.asr.get` | Transcript | $0.044/次 |
| [TikTok 视频文件地址](https://okdata.online/zh/apis/tiktok/videos/media/get/) | `tiktok.videos.media.get` | PostMedia | $0.002/次 |
| [TikTok 趋势话题榜](https://okdata.online/zh/apis/tiktok/trends/hashtags/list/) | `tiktok.trends.hashtags.list` | Trend[] | $0.002/次 · 每页约 50 条榜单 |
| [TikTok 音乐榜](https://okdata.online/zh/apis/tiktok/trends/music/list/) | `tiktok.trends.music.list` | Music[] | $0.002/次 · 每页约 10 条结果 |
| [TikTok 话题搜索](https://okdata.online/zh/apis/tiktok/hashtags/search/) | `tiktok.hashtags.search` | Topic[] | $0.002/次 · 每页约 20 条结果 |
| [TikTok 音乐搜索](https://okdata.online/zh/apis/tiktok/music/search/) | `tiktok.music.search` | Music[] | $0.002/次 · 每页约 30 条结果 |
| [TikTok 音乐详情](https://okdata.online/zh/apis/tiktok/music/get/) | `tiktok.music.get` | Music | $0.0013/次 |
| [TikTok 同款音乐视频](https://okdata.online/zh/apis/tiktok/music/videos/list/) | `tiktok.music.videos.list` | Post[] | $0.0013/次 · 每页约 15 条视频 |
| [TikTok 趋势搜索词](https://okdata.online/zh/apis/tiktok/trends/keywords/list/) | `tiktok.trends.keywords.list` | Trend[] | $0.002/次 · 每页约 20 条榜单 |

## 适合做什么

- 内容调研: `tiktok.videos.search`, `tiktok.creative_center.ads.search`, `tiktok.videos.transcript.get`, `tiktok.users.videos.list`, `tiktok.creative_center.ads.get`, `tiktok.hashtags.videos.list`, `tiktok.videos.asr.get`, `tiktok.videos.media.get`, `tiktok.trends.hashtags.list`, `tiktok.trends.music.list`, `tiktok.hashtags.search`, `tiktok.music.search`, `tiktok.music.get`, `tiktok.music.videos.list`
- 热点研究: `tiktok.videos.search`, `tiktok.hashtags.videos.list`, `tiktok.live.streamers.trending`, `tiktok.shop.products.trending`, `tiktok.trends.hashtags.list`, `tiktok.trends.music.list`, `tiktok.hashtags.search`, `tiktok.music.search`, `tiktok.music.videos.list`, `tiktok.trends.keywords.list`
- 竞品监控: `tiktok.videos.get`, `tiktok.users.get`, `tiktok.ads.search`, `tiktok.shop.products.search`, `tiktok.shop.products.get`, `tiktok.users.search`, `tiktok.users.videos.list`, `tiktok.shop.sellers.products.list`, `tiktok.users.followers.list`, `tiktok.live.users.get`, `tiktok.live.rooms.products.list`
- 口碑分析: `tiktok.videos.comments.list`, `tiktok.shop.products.reviews.list`, `tiktok.comments.replies.list`
- 找博主: `tiktok.users.get`, `tiktok.users.search`, `tiktok.users.followers.list`, `tiktok.live.streamers.trending`
- 广告情报: `tiktok.ads.search`, `tiktok.creative_center.ads.search`, `tiktok.creative_center.ads.get`
- 选品定价: `tiktok.shop.products.search`, `tiktok.shop.products.get`, `tiktok.shop.products.reviews.list`, `tiktok.shop.sellers.products.list`, `tiktok.live.rooms.products.list`, `tiktok.shop.products.trending`, `tiktok.shop.categories.list`, `tiktok.shop.categories.products.list`
- 视频转文字: `tiktok.videos.transcript.get`, `tiktok.videos.asr.get`
