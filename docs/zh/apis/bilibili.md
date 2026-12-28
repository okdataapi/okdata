# B站 API

> 视频、评论、直播和热门榜，以及番剧影视片库和排行榜、整季剧集和全部点评。

网页版：https://okdata.online/zh/apis/bilibili/

65 个接口，每次 $0.0025 到 $0.095。地区：中国大陆。不需要B站账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [B站视频搜索](https://okdata.online/zh/apis/bilibili/videos/search/) | `bilibili.search.videos` | Post[] | $0.0025/次 · 每页约 20 条视频 |
| [B站视频详情](https://okdata.online/zh/apis/bilibili/videos/get/) | `bilibili.get.video` | Post | $0.0025/次 |
| [B站视频评论](https://okdata.online/zh/apis/bilibili/videos/comments/list/) | `bilibili.list.video_comments` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [B站动态详情](https://okdata.online/zh/apis/bilibili/dynamics/get/) | `bilibili.get.dynamic` | Post | $0.0025/次 |
| [B站动态评论](https://okdata.online/zh/apis/bilibili/dynamics/comments/list/) | `bilibili.list.dynamic_comments` | Comment[] | $0.0035/次 · 每页约 20 条评论 |
| [B站热搜榜](https://okdata.online/zh/apis/bilibili/trends/list/) | `bilibili.list.trends` | Trend[] | $0.0025/次 · 每页约 50 条榜单 |
| [B站用户资料](https://okdata.online/zh/apis/bilibili/users/get/) | `bilibili.get.user` | Account | $0.0025/次 |
| [B站用户投稿](https://okdata.online/zh/apis/bilibili/users/videos/list/) | `bilibili.list.user_videos` | Post[] | $0.0025/次 · 每页约 30 条视频 |
| [B站评论回复](https://okdata.online/zh/apis/bilibili/comments/replies/list/) | `bilibili.list.comment_replies` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [B站综合热门](https://okdata.online/zh/apis/bilibili/videos/trending/) | `bilibili.trending.videos` | Post[] | $0.0025/次 · 每页约 20 条视频 |
| [B 站花火 UP 主搜索](https://okdata.online/zh/apis/bilibili/huahuo/creators/search/) | `bilibili.huahuo.creators.search` | Creator[] | $0.028/次 · 每页约 20 位达人 |
| [B 站花火 UP 主商业资料](https://okdata.online/zh/apis/bilibili/huahuo/creators/get/) | `bilibili.huahuo.creators.get` | Creator | $0.016/次 |
| [B 站花火 UP 主粉丝趋势](https://okdata.online/zh/apis/bilibili/huahuo/creators/followers/history/) | `bilibili.huahuo.creators.followers.history` | FollowerHistory | $0.016/次 |
| [B 站花火相似 UP 主](https://okdata.online/zh/apis/bilibili/huahuo/creators/similar/) | `bilibili.huahuo.creators.similar` | Creator[] | $0.016/次 · 每页约 20 位达人 |
| [B 站花火 UP 主榜单](https://okdata.online/zh/apis/bilibili/huahuo/creators/rankings/) | `bilibili.huahuo.creators.rankings` | Creator[] | $0.016/次 · 每页约 50 位达人 |
| [B站直播间信息](https://okdata.online/zh/apis/bilibili/live/rooms/get/) | `bilibili.live.rooms.get` | LiveRoom | $0.0025/次 |
| [B站用户开播状态](https://okdata.online/zh/apis/bilibili/live/users/get/) | `bilibili.live.users.get` | LiveRoom | $0.0025/次 |
| [B站弹幕](https://okdata.online/zh/apis/bilibili/videos/danmaku/list/) | `bilibili.list.video_danmaku` | Danmaku[] | $0.075/次 |
| [B站视频字幕](https://okdata.online/zh/apis/bilibili/videos/transcript/get/) | `bilibili.get.video_transcript` | Transcript | $0.005/次 |
| [B站视频语音转文字](https://okdata.online/zh/apis/bilibili/videos/asr/get/) | `bilibili.videos.asr.get` | Transcript | $0.06/次 |
| [B站用户搜索](https://okdata.online/zh/apis/bilibili/users/search/) | `bilibili.search.users` | Account[] | $0.0025/次 · 每页约 20 个账号 |
| [B站视频音频流地址](https://okdata.online/zh/apis/bilibili/videos/media/get/) | `bilibili.get.video_media` | PostMedia | $0.005/次 |
| [B站相关推荐视频](https://okdata.online/zh/apis/bilibili/videos/related/list/) | `bilibili.related.videos` | Post[] | $0.06/次 · 每页约 40 条帖子 |
| [B站每周必看](https://okdata.online/zh/apis/bilibili/videos/weekly/list/) | `bilibili.list.weekly_videos` | Post[] | $0.06/次 · 每页约 50 条帖子 |
| [B站入站必刷](https://okdata.online/zh/apis/bilibili/videos/classics/list/) | `bilibili.list.classic_videos` | Post[] | $0.06/次 · 每页约 100 条帖子 |
| [B站 UP 主合集](https://okdata.online/zh/apis/bilibili/users/collections/list/) | `bilibili.list.user_collections` | ChannelsCollection[] | $0.06/次 · 每页约 20 条结果 |
| [B站合集视频](https://okdata.online/zh/apis/bilibili/collections/videos/list/) | `bilibili.list.collection_videos` | Post[] | $0.06/次 · 每页约 30 条视频 |
| [B站动态评论回复](https://okdata.online/zh/apis/bilibili/dynamics/comments/replies/list/) | `bilibili.list.dynamic_comment_replies` | Comment[] | $0.035/次 · 每页约 20 条评论 |
| [B 站番剧和剧集详情](https://okdata.online/zh/apis/bilibili/bangumi/get/) | `bilibili.get.bangumi` | MediaTitle | $0.0025/次 |
| [B 站番剧分集评论](https://okdata.online/zh/apis/bilibili/bangumi/comments/list/) | `bilibili.list.episode_comments` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [B 站 UP 主动态](https://okdata.online/zh/apis/bilibili/users/dynamics/list/) | `bilibili.list.user_dynamics` | Post[] | $0.0025/次 · 每页约 12 条帖子 |
| [B 站游戏详情](https://okdata.online/zh/apis/bilibili/games/get/) | `bilibili.get.game` | Product | $0.0025/次 |
| [B 站游戏评分](https://okdata.online/zh/apis/bilibili/games/review_summary/get/) | `bilibili.get.game_review_summary` | ReviewSummary | $0.0025/次 |
| [B 站游戏评价](https://okdata.online/zh/apis/bilibili/games/reviews/list/) | `bilibili.list.game_reviews` | Review[] | $0.0025/次 · 每页约 10 条评价 |
| [B 站游戏评价的回复](https://okdata.online/zh/apis/bilibili/games/reviews/replies/list/) | `bilibili.list.game_review_replies` | Comment[] | $0.0025/次 · 每页约 10 条评论 |
| [B 站游戏搜索](https://okdata.online/zh/apis/bilibili/games/search/) | `bilibili.search.games` | Product[] | $0.0025/次 · 每页约 20 个商品 |
| [B 站游戏榜单](https://okdata.online/zh/apis/bilibili/games/trending/) | `bilibili.trending.games` | Product[] | $0.0025/次 · 每页约 20 个商品 |
| [B 站花火 X火商品榜](https://okdata.online/zh/apis/bilibili/huahuo/products/trending/) | `bilibili.trending.huahuo_products` | Product[] | $0.016/次 · 每页约 90 个商品 |
| [B 站花火视频榜](https://okdata.online/zh/apis/bilibili/huahuo/videos/trending/) | `bilibili.trending.huahuo_videos` | Post[] | $0.016/次 · 每页约 15 条视频 |
| [B 站游戏开测表](https://okdata.online/zh/apis/bilibili/games/tests/list/) | `bilibili.list.game_tests` | Product[] | $0.0025/次 · 每页约 20 个商品 |
| [B 站相关游戏](https://okdata.online/zh/apis/bilibili/games/related/list/) | `bilibili.related.games` | Product[] | $0.0025/次 · 每页约 10 个商品 |
| [B 站游戏攻略搜索](https://okdata.online/zh/apis/bilibili/games/guides/search/) | `bilibili.search.game_guides` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [B 站首页推荐](https://okdata.online/zh/apis/bilibili/home/videos/list/) | `bilibili.list.home_videos` | Post[] | $0.0025/次 · 每页约 8 条视频 |
| [B 站花火 X火种草榜](https://okdata.online/zh/apis/bilibili/huahuo/creators/seeding/trending/) | `bilibili.trending.huahuo_seeding_creators` | Creator[] | $0.016/次 · 每页约 50 位达人 |
| [B 站花火行业带货 UP 主榜](https://okdata.online/zh/apis/bilibili/huahuo/creators/commerce/trending/) | `bilibili.trending.huahuo_commerce_creators` | Creator[] | $0.016/次 · 每页约 50 位达人 |
| [B 站花火商品带货 UP 主](https://okdata.online/zh/apis/bilibili/huahuo/products/creators/list/) | `bilibili.list.huahuo_product_creators` | Creator[] | $0.016/次 · 每页约 50 位达人 |
| [B 站花火 UP 主近期稿件](https://okdata.online/zh/apis/bilibili/huahuo/creators/videos/list/) | `bilibili.list.huahuo_creator_videos` | Post[] | $0.016/次 · 每页约 10 条视频 |
| [B 站花火 UP 主稿件表现](https://okdata.online/zh/apis/bilibili/huahuo/creators/metrics/get/) | `bilibili.get.huahuo_creator_metrics` | HuahuoCreatorMetrics | $0.016/次 |
| [B 站花火 UP 主稿件高光](https://okdata.online/zh/apis/bilibili/huahuo/creators/highlights/get/) | `bilibili.get.huahuo_creator_highlights` | HuahuoCreatorMetrics | $0.016/次 |
| [B 站番剧点评](https://okdata.online/zh/apis/bilibili/bangumi/reviews/list/) | `bilibili.list.bangumi_reviews` | Review[] | $0.005/次 · 每页约 6 条评价 |
| [B 站番剧更新时间表](https://okdata.online/zh/apis/bilibili/bangumi/schedule/list/) | `bilibili.list.bangumi_schedule` | MediaTitle[] | $0.095/次 · 每页约 50 条结果 |
| [B 站漫画榜](https://okdata.online/zh/apis/bilibili/manga/trending/) | `bilibili.trending.manga` | MediaTitle[] | $0.095/次 · 每页约 50 条结果 |
| [B 站话题动态](https://okdata.online/zh/apis/bilibili/topics/posts/list/) | `bilibili.list.topic_posts` | Post[] | $0.06/次 · 每页约 20 条帖子 |
| [B站排行榜](https://okdata.online/zh/apis/bilibili/videos/ranking/list/) | `bilibili.list.video_ranking` | Post[] | $0.016/次 · 每页约 100 条帖子 |
| [B站分区视频](https://okdata.online/zh/apis/bilibili/categories/videos/list/) | `bilibili.list.category_videos` | Post[] | $0.028/次 · 每页约 50 条视频 |
| [B站正在直播的直播间](https://okdata.online/zh/apis/bilibili/live/rooms/list/) | `bilibili.list.live_rooms` | LiveRoom[] | $0.028/次 · 每页约 30 条结果 |
| [B站话题搜索](https://okdata.online/zh/apis/bilibili/topics/search/) | `bilibili.search.topics` | Topic[] | $0.06/次 · 每页约 20 条结果 |
| [B站话题详情](https://okdata.online/zh/apis/bilibili/topics/get/) | `bilibili.get.topic` | Topic | $0.0025/次 |
| [B站搜索联想词](https://okdata.online/zh/apis/bilibili/keywords/related/) | `bilibili.related.keywords` | KeywordRelated[] | $0.0025/次 · 每页约 10 条结果 |
| [B站会员购演出和展览](https://okdata.online/zh/apis/bilibili/events/list/) | `bilibili.list.events` | Event[] | $0.028/次 · 每页约 16 条结果 |
| [B站会员购活动场次和票档](https://okdata.online/zh/apis/bilibili/events/get/) | `bilibili.get.event` | Event | $0.0025/次 |
| [B 站番剧分集列表](https://okdata.online/zh/apis/bilibili/bangumi/episodes/list/) | `bilibili.list.bangumi_episodes` | Post[] | $0.028/次 · 每页约 20 条帖子 |
| [B 站番剧影视片库](https://okdata.online/zh/apis/bilibili/bangumi/library/list/) | `bilibili.list.bangumi_library` | MediaTitle[] | $0.045/次 · 每页约 20 条结果 |
| [B 站番剧影视热门榜](https://okdata.online/zh/apis/bilibili/bangumi/ranking/list/) | `bilibili.list.bangumi_ranking` | MediaTitle[] | $0.095/次 · 每页约 100 条结果 |
| [B 站番剧全部点评](https://okdata.online/zh/apis/bilibili/bangumi/reviews/all/list/) | `bilibili.list.all_bangumi_reviews` | Review[] | $0.022/次 · 每页约 20 条评价 |

## 适合做什么

- 内容调研: `bilibili.search.videos`, `bilibili.get.dynamic`, `bilibili.list.user_videos`, `bilibili.trending.videos`, `bilibili.list.video_danmaku`, `bilibili.get.video_transcript`, `bilibili.videos.asr.get`, `bilibili.get.video_media`, `bilibili.related.videos`, `bilibili.list.weekly_videos`, `bilibili.list.classic_videos`, `bilibili.list.user_collections`, `bilibili.list.collection_videos`, `bilibili.get.bangumi`, `bilibili.list.episode_comments`, `bilibili.list.user_dynamics`, `bilibili.search.game_guides`, `bilibili.list.home_videos`, `bilibili.list.bangumi_reviews`, `bilibili.list.bangumi_schedule`, `bilibili.trending.manga`, `bilibili.list.topic_posts`, `bilibili.list.category_videos`, `bilibili.related.keywords`, `bilibili.list.bangumi_episodes`, `bilibili.list.bangumi_library`, `bilibili.list.bangumi_ranking`, `bilibili.list.all_bangumi_reviews`
- 竞品监控: `bilibili.get.video`, `bilibili.get.dynamic`, `bilibili.get.user`, `bilibili.list.user_videos`, `bilibili.huahuo.creators.followers.history`, `bilibili.live.rooms.get`, `bilibili.live.users.get`, `bilibili.search.users`, `bilibili.related.videos`, `bilibili.list.user_collections`, `bilibili.list.collection_videos`, `bilibili.list.user_dynamics`, `bilibili.get.game`, `bilibili.related.games`
- 口碑分析: `bilibili.list.video_comments`, `bilibili.list.dynamic_comments`, `bilibili.list.comment_replies`, `bilibili.list.video_danmaku`, `bilibili.list.dynamic_comment_replies`, `bilibili.list.episode_comments`, `bilibili.get.game_review_summary`, `bilibili.list.game_reviews`, `bilibili.list.game_review_replies`, `bilibili.list.bangumi_reviews`, `bilibili.list.all_bangumi_reviews`
- 热点研究: `bilibili.list.trends`, `bilibili.trending.videos`, `bilibili.list.weekly_videos`, `bilibili.list.classic_videos`, `bilibili.get.bangumi`, `bilibili.trending.games`, `bilibili.trending.huahuo_products`, `bilibili.list.game_tests`, `bilibili.list.home_videos`, `bilibili.list.bangumi_schedule`, `bilibili.trending.manga`, `bilibili.list.topic_posts`, `bilibili.list.video_ranking`, `bilibili.list.category_videos`, `bilibili.list.live_rooms`, `bilibili.search.topics`, `bilibili.get.topic`, `bilibili.related.keywords`, `bilibili.list.events`, `bilibili.get.event`, `bilibili.list.bangumi_library`, `bilibili.list.bangumi_ranking`
- 找博主: `bilibili.get.user`, `bilibili.huahuo.creators.search`, `bilibili.huahuo.creators.get`, `bilibili.huahuo.creators.followers.history`, `bilibili.huahuo.creators.similar`, `bilibili.huahuo.creators.rankings`, `bilibili.search.users`, `bilibili.trending.huahuo_videos`, `bilibili.trending.huahuo_seeding_creators`, `bilibili.trending.huahuo_commerce_creators`, `bilibili.list.huahuo_product_creators`, `bilibili.list.huahuo_creator_videos`, `bilibili.get.huahuo_creator_metrics`, `bilibili.get.huahuo_creator_highlights`, `bilibili.list.live_rooms`
- 视频转文字: `bilibili.get.video_transcript`, `bilibili.videos.asr.get`
- 选品定价: `bilibili.get.game`, `bilibili.get.game_review_summary`, `bilibili.list.game_reviews`, `bilibili.search.games`, `bilibili.trending.games`, `bilibili.trending.huahuo_products`, `bilibili.list.game_tests`, `bilibili.related.games`, `bilibili.search.game_guides`, `bilibili.trending.huahuo_commerce_creators`, `bilibili.list.huahuo_product_creators`
- 广告情报: `bilibili.trending.huahuo_videos`
