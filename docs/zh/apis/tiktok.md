# TikTok API

> 全球的视频、账号、评论和直播，以及账号粉丝的国家分布。

网页版：https://okdata.online/zh/apis/tiktok/

56 个接口，每次 $0.0025 到 $0.12。地区：海外。不需要TikTok账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) | `tiktok.search.videos` | Post[] | $0.0025/次 · 每页约 30 条视频 |
| [TikTok 视频详情](https://okdata.online/zh/apis/tiktok/videos/get/) | `tiktok.get.video` | Post | $0.0025/次 |
| [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/) | `tiktok.list.video_comments` | Comment[] | $0.0025/次 · 每页约 50 条评论 |
| [TikTok 账号信息](https://okdata.online/zh/apis/tiktok/users/get/) | `tiktok.get.user` | Account | $0.0025/次 |
| [TikTok 广告库搜索](https://okdata.online/zh/apis/tiktok/ads/search/) | `tiktok.search.ads` | Ad[] | $0.005/次 · 每页约 12 条广告 |
| [TikTok 创意中心热门广告](https://okdata.online/zh/apis/tiktok/creative_center/ads/search/) | `tiktok.search.creative_center_ads` | Ad[] | $0.0025/次 · 每页约 20 条广告 |
| [TikTok Shop 商品搜索](https://okdata.online/zh/apis/tiktok/shop/products/search/) | `tiktok.search.shop_products` | Product[] | $0.005/次 · 每页约 30 个商品 |
| [TikTok Shop 商品详情](https://okdata.online/zh/apis/tiktok/shop/products/get/) | `tiktok.get.shop_product` | Product | $0.005/次 |
| [TikTok Shop 商品评价](https://okdata.online/zh/apis/tiktok/shop/products/reviews/list/) | `tiktok.list.shop_product_reviews` | Review[] | $0.005/次 · 每页约 20 条评价 |
| [TikTok 视频字幕](https://okdata.online/zh/apis/tiktok/videos/transcript/get/) | `tiktok.get.video_transcript` | Transcript | $0.0025/次 |
| [TikTok 评论回复](https://okdata.online/zh/apis/tiktok/comments/replies/list/) | `tiktok.list.comment_replies` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [TikTok 账号搜索](https://okdata.online/zh/apis/tiktok/users/search/) | `tiktok.search.users` | Account[] | $0.0025/次 · 每页约 30 个账号 |
| [TikTok 账号作品](https://okdata.online/zh/apis/tiktok/users/videos/list/) | `tiktok.list.user_videos` | Post[] | $0.0025/次 · 每页约 10 条视频 |
| [TikTok 创意中心热门广告详情](https://okdata.online/zh/apis/tiktok/creative_center/ads/get/) | `tiktok.get.creative_center_ad` | Ad | $0.0025/次 |
| [TikTok Shop 店铺商品](https://okdata.online/zh/apis/tiktok/shop/sellers/products/list/) | `tiktok.list.shop_seller_products` | Product[] | $0.0025/次 · 每页约 20 个商品 |
| [TikTok Shop 店铺链接转店铺 ID](https://okdata.online/zh/apis/tiktok/shop/sellers/resolve/) | `tiktok.resolve.shop_seller` | Shop | $0.0025/次 |
| [TikTok 话题作品](https://okdata.online/zh/apis/tiktok/hashtags/videos/list/) | `tiktok.list.hashtag_videos` | Post[] | $0.0035/次 · 每页约 20 条视频 |
| [TikTok 话题详情](https://okdata.online/zh/apis/tiktok/hashtags/get/) | `tiktok.get.hashtag` | Topic | $0.0025/次 |
| [TikTok 账号转发](https://okdata.online/zh/apis/tiktok/users/reposts/list/) | `tiktok.list.user_reposts` | Post[] | $0.0025/次 · 每页约 30 条帖子 |
| [TikTok 账号合集](https://okdata.online/zh/apis/tiktok/users/playlists/list/) | `tiktok.list.user_playlists` | ChannelsCollection[] | $0.0025/次 · 每页约 30 条结果 |
| [TikTok 合集视频](https://okdata.online/zh/apis/tiktok/playlists/videos/list/) | `tiktok.list.playlist_videos` | Post[] | $0.0025/次 · 每页约 30 条视频 |
| [TikTok 直播搜索](https://okdata.online/zh/apis/tiktok/live/rooms/search/) | `tiktok.search.live_rooms` | LiveRoom[] | $0.0025/次 · 每页约 20 条结果 |
| [TikTok 图文搜索](https://okdata.online/zh/apis/tiktok/image_posts/search/) | `tiktok.search.image_posts` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [TikTok 相似账号](https://okdata.online/zh/apis/tiktok/users/related/) | `tiktok.related.users` | Account[] | $0.0025/次 · 每页约 30 个账号 |
| [TikTok 搜索联想词](https://okdata.online/zh/apis/tiktok/suggestions/list/) | `tiktok.list.search_suggestions` | Trend[] | $0.0025/次 · 每页约 10 条榜单 |
| [TikTok Shop 带货达人](https://okdata.online/zh/apis/tiktok/shop/creators/get/) | `tiktok.get.shop_creator` | Creator | $0.0025/次 |
| [TikTok 探索页视频](https://okdata.online/zh/apis/tiktok/explore/videos/list/) | `tiktok.list.explore_videos` | Post[] | $0.0025/次 · 每页约 16 条视频 |
| [TikTok 账号开播状态](https://okdata.online/zh/apis/tiktok/live/users/get/) | `tiktok.live.users.get` | LiveRoom | $0.0025/次 |
| [TikTok 直播间商品](https://okdata.online/zh/apis/tiktok/live/rooms/products/list/) | `tiktok.live.rooms.products.list` | Product[] | $0.0025/次 · 每页约 15 个商品 |
| [TikTok 直播带货榜](https://okdata.online/zh/apis/tiktok/live/streamers/trending/) | `tiktok.live.streamers.trending` | LiveStreamer[] | $0.0025/次 · 每页约 99 条结果 |
| [TikTok Shop 热卖榜](https://okdata.online/zh/apis/tiktok/shop/products/trending/) | `tiktok.shop.products.trending` | Product[] | $0.0025/次 · 每页约 20 个商品 |
| [TikTok Shop 类目](https://okdata.online/zh/apis/tiktok/shop/categories/list/) | `tiktok.shop.categories.list` | ProductCategory[] | $0.0025/次 · 每页约 300 条结果 |
| [TikTok Shop 类目商品](https://okdata.online/zh/apis/tiktok/shop/categories/products/list/) | `tiktok.shop.categories.products.list` | Product[] | $0.0025/次 · 每页约 15 个商品 |
| [TikTok 视频语音转文字](https://okdata.online/zh/apis/tiktok/videos/asr/get/) | `tiktok.videos.asr.get` | Transcript | $0.06/次 |
| [TikTok 视频文件地址](https://okdata.online/zh/apis/tiktok/videos/media/get/) | `tiktok.get.video_media` | PostMedia | $0.0025/次 |
| [TikTok 趋势话题榜](https://okdata.online/zh/apis/tiktok/trends/hashtags/list/) | `tiktok.trends.hashtags.list` | Trend[] | $0.0025/次 · 每页约 50 条榜单 |
| [TikTok 趋势话题榜往期](https://okdata.online/zh/apis/tiktok/trends/hashtags/history/) | `tiktok.trends.hashtags.history` | Trend[] | $0.0025/次 · 每页约 150 条榜单 |
| [TikTok 音乐榜](https://okdata.online/zh/apis/tiktok/trends/music/list/) | `tiktok.trends.music.list` | Music[] | $0.0025/次 · 每页约 10 条结果 |
| [TikTok 话题搜索](https://okdata.online/zh/apis/tiktok/hashtags/search/) | `tiktok.hashtags.search` | Topic[] | $0.0025/次 · 每页约 20 条结果 |
| [TikTok 音乐搜索](https://okdata.online/zh/apis/tiktok/music/search/) | `tiktok.music.search` | Music[] | $0.0025/次 · 每页约 30 条结果 |
| [TikTok 音乐详情](https://okdata.online/zh/apis/tiktok/music/get/) | `tiktok.get.music` | Music | $0.0025/次 |
| [TikTok 同款音乐视频](https://okdata.online/zh/apis/tiktok/music/videos/list/) | `tiktok.list.music_videos` | Post[] | $0.0025/次 · 每页约 15 条视频 |
| [TikTok 趋势搜索词](https://okdata.online/zh/apis/tiktok/trends/keywords/list/) | `tiktok.trends.keywords.list` | Trend[] | $0.0025/次 · 每页约 100 条榜单 |
| [TikTok 广告库广告详情](https://okdata.online/zh/apis/tiktok/ads/get/) | `tiktok.get.ad` | Ad | $0.005/次 |
| [TikTok 热门推荐](https://okdata.online/zh/apis/tiktok/videos/trending/) | `tiktok.trending.videos` | Post[] | $0.005/次 · 每页约 15 条视频 |
| [TikTok 视频逐日数据](https://okdata.online/zh/apis/tiktok/videos/metrics/) | `tiktok.metrics.video` | Post | $0.0025/次 |
| [TikTok 视频刷量检测](https://okdata.online/zh/apis/tiktok/videos/fake_views/get/) | `tiktok.get.video_fake_views` | Post | $0.022/次 |
| [TikTok 账号涨粉节点](https://okdata.online/zh/apis/tiktok/users/milestones/get/) | `tiktok.history.user_milestones` | Account | $0.0025/次 |
| [TikTok 地点搜索](https://okdata.online/zh/apis/tiktok/places/search/) | `tiktok.search.places` | Place[] | $0.0025/次 · 每页约 20 条结果 |
| [TikTok 热门视频榜（美国）](https://okdata.online/zh/apis/tiktok/creative_center/videos/trending/) | `tiktok.trending.creative_center_videos` | Post[] | $0.0025/次 · 每页约 50 条视频 |
| [TikTok 趋势话题详情](https://okdata.online/zh/apis/tiktok/trends/hashtags/metrics/) | `tiktok.metrics.trending_hashtag` | Topic | $0.0025/次 |
| [TikTok 分类推荐直播间](https://okdata.online/zh/apis/tiktok/live/rooms/recommended/) | `tiktok.list.recommended_lives` | LiveRoom[] | $0.0025/次 · 每页约 12 条结果 |
| [TikTok Shop 搜索联想词](https://okdata.online/zh/apis/tiktok/shop/suggestions/list/) | `tiktok.list.shop_search_suggestions` | Trend[] | $0.0025/次 · 每页约 20 条榜单 |
| [TikTok 热门广告逐秒分析](https://okdata.online/zh/apis/tiktok/creative_center/ads/metrics/) | `tiktok.metrics.creative_center_ad` | Ad | $0.0025/次 |
| [TikTok 视频评论关键词](https://okdata.online/zh/apis/tiktok/videos/comment_keywords/list/) | `tiktok.list.video_comment_keywords` | Trend[] | $0.0025/次 · 每页约 20 条榜单 |
| [TikTok 账号粉丝国家分布](https://okdata.online/zh/apis/tiktok/users/audience/get/) | `tiktok.get.user_audience` | Audience | $0.12/次 |

## 适合做什么

- 内容调研: `tiktok.search.videos`, `tiktok.search.creative_center_ads`, `tiktok.get.video_transcript`, `tiktok.list.user_videos`, `tiktok.get.creative_center_ad`, `tiktok.list.hashtag_videos`, `tiktok.get.hashtag`, `tiktok.list.user_reposts`, `tiktok.list.user_playlists`, `tiktok.list.playlist_videos`, `tiktok.search.image_posts`, `tiktok.list.search_suggestions`, `tiktok.list.explore_videos`, `tiktok.videos.asr.get`, `tiktok.get.video_media`, `tiktok.trends.hashtags.list`, `tiktok.trends.hashtags.history`, `tiktok.trends.music.list`, `tiktok.hashtags.search`, `tiktok.music.search`, `tiktok.get.music`, `tiktok.list.music_videos`, `tiktok.trending.videos`, `tiktok.metrics.video`, `tiktok.search.places`, `tiktok.trending.creative_center_videos`, `tiktok.metrics.trending_hashtag`, `tiktok.list.video_comment_keywords`
- 热点研究: `tiktok.search.videos`, `tiktok.list.hashtag_videos`, `tiktok.get.hashtag`, `tiktok.search.image_posts`, `tiktok.list.search_suggestions`, `tiktok.list.explore_videos`, `tiktok.live.streamers.trending`, `tiktok.shop.products.trending`, `tiktok.trends.hashtags.list`, `tiktok.trends.hashtags.history`, `tiktok.trends.music.list`, `tiktok.hashtags.search`, `tiktok.music.search`, `tiktok.list.music_videos`, `tiktok.trends.keywords.list`, `tiktok.trending.videos`, `tiktok.search.places`, `tiktok.trending.creative_center_videos`, `tiktok.metrics.trending_hashtag`, `tiktok.list.recommended_lives`, `tiktok.list.shop_search_suggestions`
- 竞品监控: `tiktok.get.video`, `tiktok.get.user`, `tiktok.search.ads`, `tiktok.search.shop_products`, `tiktok.get.shop_product`, `tiktok.search.users`, `tiktok.list.user_videos`, `tiktok.list.shop_seller_products`, `tiktok.resolve.shop_seller`, `tiktok.list.user_reposts`, `tiktok.list.user_playlists`, `tiktok.list.playlist_videos`, `tiktok.search.live_rooms`, `tiktok.related.users`, `tiktok.live.users.get`, `tiktok.live.rooms.products.list`, `tiktok.get.ad`, `tiktok.metrics.video`, `tiktok.get.video_fake_views`, `tiktok.history.user_milestones`
- 口碑分析: `tiktok.list.video_comments`, `tiktok.list.shop_product_reviews`, `tiktok.list.comment_replies`, `tiktok.list.video_comment_keywords`
- 找博主: `tiktok.get.user`, `tiktok.search.users`, `tiktok.search.live_rooms`, `tiktok.related.users`, `tiktok.get.shop_creator`, `tiktok.live.streamers.trending`, `tiktok.get.video_fake_views`, `tiktok.history.user_milestones`, `tiktok.list.recommended_lives`, `tiktok.get.user_audience`
- 广告情报: `tiktok.search.ads`, `tiktok.search.creative_center_ads`, `tiktok.get.creative_center_ad`, `tiktok.get.ad`, `tiktok.trending.creative_center_videos`, `tiktok.metrics.creative_center_ad`
- 选品定价: `tiktok.search.shop_products`, `tiktok.get.shop_product`, `tiktok.list.shop_product_reviews`, `tiktok.list.shop_seller_products`, `tiktok.resolve.shop_seller`, `tiktok.get.shop_creator`, `tiktok.live.rooms.products.list`, `tiktok.shop.products.trending`, `tiktok.shop.categories.list`, `tiktok.shop.categories.products.list`, `tiktok.list.shop_search_suggestions`
- 视频转文字: `tiktok.get.video_transcript`, `tiktok.videos.asr.get`
