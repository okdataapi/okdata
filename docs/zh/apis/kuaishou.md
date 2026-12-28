# 快手 API

> 视频、账号、评论、直播和热榜，以及小店商品、带图评价和店铺。

网页版：https://okdata.online/zh/apis/kuaishou/

24 个接口，每次 $0.0025 到 $0.06。地区：中国大陆。不需要快手账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [快手视频搜索](https://okdata.online/zh/apis/kuaishou/videos/search/) | `kuaishou.search.videos` | Post[] | $0.022/次 · 每页约 10 条视频 |
| [快手作品详情](https://okdata.online/zh/apis/kuaishou/videos/get/) | `kuaishou.get.video` | Post | $0.0025/次 |
| [快手作品评论](https://okdata.online/zh/apis/kuaishou/videos/comments/list/) | `kuaishou.list.video_comments` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [快手评论回复](https://okdata.online/zh/apis/kuaishou/comments/replies/list/) | `kuaishou.list.comment_replies` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [快手账号信息](https://okdata.online/zh/apis/kuaishou/users/get/) | `kuaishou.get.user` | Account | $0.022/次 |
| [快手账号搜索](https://okdata.online/zh/apis/kuaishou/users/search/) | `kuaishou.search.users` | Account[] | $0.022/次 · 每页约 20 个账号 |
| [快手账号作品](https://okdata.online/zh/apis/kuaishou/users/videos/list/) | `kuaishou.list.user_videos` | Post[] | $0.022/次 · 每页约 20 条视频 |
| [快手热榜](https://okdata.online/zh/apis/kuaishou/trends/list/) | `kuaishou.list.trends` | Trend[] | $0.0025/次 · 每页约 51 条榜单 |
| [快手账号开播状态](https://okdata.online/zh/apis/kuaishou/live/users/get/) | `kuaishou.live.users.get` | LiveRoom | $0.0025/次 |
| [快手直播榜](https://okdata.online/zh/apis/kuaishou/live/rooms/trending/) | `kuaishou.live.rooms.trending` | LiveRoom[] | $0.0025/次 · 每页约 50 条结果 |
| [快手购物榜热销商品](https://okdata.online/zh/apis/kuaishou/live/products/trending/) | `kuaishou.live.products.trending` | Product[] | $0.0025/次 · 每页约 50 个商品 |
| [快手视频转文字](https://okdata.online/zh/apis/kuaishou/videos/transcript/get/) | `kuaishou.get.video_transcript` | Transcript | $0.06/次 |
| [快手视频文件地址](https://okdata.online/zh/apis/kuaishou/videos/media/get/) | `kuaishou.get.video_media` | PostMedia | $0.0025/次 |
| [快手分类热榜](https://okdata.online/zh/apis/kuaishou/hotspots/list/) | `kuaishou.hotspots.list` | Trend[] | $0.0025/次 · 每页约 50 条榜单 |
| [快手品牌榜](https://okdata.online/zh/apis/kuaishou/brands/trending/) | `kuaishou.brands.trending` | Trend[] | $0.0025/次 · 每页约 50 条榜单 |
| [快手音乐榜](https://okdata.online/zh/apis/kuaishou/music/trending/) | `kuaishou.music.trending` | Music[] | $0.0025/次 · 每页约 25 条结果 |
| [快手直播搜索](https://okdata.online/zh/apis/kuaishou/live/search/) | `kuaishou.search.live_rooms` | LiveRoom[] | $0.022/次 · 每页约 10 条结果 |
| [快手热搜人物榜](https://okdata.online/zh/apis/kuaishou/users/trending/) | `kuaishou.trending.users` | Account[] | $0.0025/次 · 每页约 50 个账号 |
| [快手精选推荐](https://okdata.online/zh/apis/kuaishou/home/videos/list/) | `kuaishou.list.home_videos` | Post[] | $0.0025/次 · 每页约 4 条视频 |
| [快手音乐搜索](https://okdata.online/zh/apis/kuaishou/music/search/) | `kuaishou.search.music` | Music[] | $0.022/次 · 每页约 48 条结果 |
| [快手图文作品搜索](https://okdata.online/zh/apis/kuaishou/images/search/) | `kuaishou.search.images` | Post[] | $0.022/次 · 每页约 20 条帖子 |
| [快手小店商品详情](https://okdata.online/zh/apis/kuaishou/products/get/) | `kuaishou.get.product` | Product | $0.035/次 |
| [快手小店商品带图评价](https://okdata.online/zh/apis/kuaishou/products/reviews/list/) | `kuaishou.list.product_reviews` | Review[] | $0.035/次 · 每页约 10 条评价 |
| [快手小店店铺资料](https://okdata.online/zh/apis/kuaishou/shops/get/) | `kuaishou.get.shop` | Shop | $0.012/次 |

## 适合做什么

- 内容调研: `kuaishou.search.videos`, `kuaishou.get.video`, `kuaishou.get.video_transcript`, `kuaishou.get.video_media`, `kuaishou.music.trending`, `kuaishou.list.home_videos`, `kuaishou.search.music`, `kuaishou.search.images`
- 竞品监控: `kuaishou.search.videos`, `kuaishou.get.video`, `kuaishou.get.user`, `kuaishou.search.users`, `kuaishou.list.user_videos`, `kuaishou.live.users.get`, `kuaishou.brands.trending`, `kuaishou.search.live_rooms`, `kuaishou.get.product`, `kuaishou.get.shop`
- 口碑分析: `kuaishou.list.video_comments`, `kuaishou.list.comment_replies`, `kuaishou.list.product_reviews`
- 找博主: `kuaishou.get.user`, `kuaishou.search.users`, `kuaishou.live.rooms.trending`, `kuaishou.search.live_rooms`, `kuaishou.trending.users`
- 热点研究: `kuaishou.list.trends`, `kuaishou.live.rooms.trending`, `kuaishou.live.products.trending`, `kuaishou.hotspots.list`, `kuaishou.brands.trending`, `kuaishou.music.trending`, `kuaishou.trending.users`, `kuaishou.list.home_videos`, `kuaishou.search.music`
- 选品定价: `kuaishou.live.products.trending`, `kuaishou.get.product`, `kuaishou.list.product_reviews`, `kuaishou.get.shop`
- 视频转文字: `kuaishou.get.video_transcript`
