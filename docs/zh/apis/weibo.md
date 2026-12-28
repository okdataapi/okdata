# 微博 API

> 微博、账号、头条文章和音频、直播间、视频频道、热搜榜和今日热搜及每条热搜的记录，以及话题和关键词的数据走势。

网页版：https://okdata.online/zh/apis/weibo/

43 个接口，每次 $0.0025 到 $0.06。地区：中国大陆。不需要微博账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) | `weibo.search.posts` | Post[] | $0.0025/次 · 每页约 10 条帖子 |
| [微博热搜](https://okdata.online/zh/apis/weibo/trends/list/) | `weibo.list.trends` | Trend[] | $0.0025/次 · 每页约 50 条榜单 |
| [微博账号信息](https://okdata.online/zh/apis/weibo/users/get/) | `weibo.get.user` | Account | $0.0025/次 |
| [微博详情](https://okdata.online/zh/apis/weibo/posts/get/) | `weibo.get.post` | Post | $0.0025/次 |
| [微博评论](https://okdata.online/zh/apis/weibo/posts/comments/list/) | `weibo.list.post_comments` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [微博评论回复](https://okdata.online/zh/apis/weibo/comments/replies/list/) | `weibo.list.comment_replies` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [微博用户微博](https://okdata.online/zh/apis/weibo/users/posts/list/) | `weibo.list.user_posts` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [微博用户搜索](https://okdata.online/zh/apis/weibo/users/search/) | `weibo.search.users` | Account[] | $0.0025/次 · 每页约 20 个账号 |
| [微博用户视频](https://okdata.online/zh/apis/weibo/users/videos/list/) | `weibo.users.videos.list` | Post[] | $0.0025/次 · 每页约 20 条视频 |
| [微博视频转文字](https://okdata.online/zh/apis/weibo/videos/transcript/get/) | `weibo.videos.transcript.get` | Transcript | $0.06/次 |
| [微博话题搜索](https://okdata.online/zh/apis/weibo/topics/search/) | `weibo.search.topics` | Topic[] | $0.0025/次 · 每页约 20 条结果 |
| [微博转发列表](https://okdata.online/zh/apis/weibo/posts/reposts/list/) | `weibo.list.post_reposts` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [微博按时间段搜索](https://okdata.online/zh/apis/weibo/posts/timerange/search/) | `weibo.search.post_timerange` | Post[] | $0.0025/次 · 每页约 10 条帖子 |
| [微博视频/图片文件地址](https://okdata.online/zh/apis/weibo/posts/media/get/) | `weibo.get.post_media` | PostMedia | $0.0025/次 |
| [微博分类热榜](https://okdata.online/zh/apis/weibo/hotspots/list/) | `weibo.hotspots.list` | Trend[] | $0.0025/次 · 每页约 50 条榜单 |
| [微博智搜回答](https://okdata.online/zh/apis/weibo/ai_answers/get/) | `weibo.ai_answers.get` | Serp | $0.0025/次 |
| [微博账号内搜索](https://okdata.online/zh/apis/weibo/users/posts/search/) | `weibo.search.user_posts` | Post[] | $0.0025/次 · 每页约 48 条帖子 |
| [微博热门榜](https://okdata.online/zh/apis/weibo/posts/trending/) | `weibo.trending.posts` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [微博用户文章](https://okdata.online/zh/apis/weibo/users/articles/list/) | `weibo.list.user_articles` | Post[] | $0.0025/次 · 每页约 10 篇文章 |
| [微博用户的视频合集](https://okdata.online/zh/apis/weibo/users/collections/list/) | `weibo.list.user_collections` | ChannelsCollection[] | $0.0025/次 · 每页约 20 条结果 |
| [微博合集里的视频](https://okdata.online/zh/apis/weibo/collections/videos/list/) | `weibo.list.collection_videos` | Post[] | $0.0025/次 · 每页约 20 条视频 |
| [微博首页推荐](https://okdata.online/zh/apis/weibo/home/posts/list/) | `weibo.list.home_posts` | Post[] | $0.0025/次 · 每页约 10 条帖子 |
| [微博精选视频](https://okdata.online/zh/apis/weibo/videos/featured/list/) | `weibo.list.featured_videos` | Post[] | $0.0025/次 · 每页约 10 条帖子 |
| [微博相似搜索词](https://okdata.online/zh/apis/weibo/keywords/related/) | `weibo.related.keywords` | KeywordRelated[] | $0.0025/次 · 每页约 50 条结果 |
| [微博图片搜索](https://okdata.online/zh/apis/weibo/images/search/) | `weibo.search.images` | ImageResult[] | $0.0025/次 · 每页约 20 条结果 |
| [微博用户相册](https://okdata.online/zh/apis/weibo/users/photos/list/) | `weibo.list.user_photos` | ImageResult[] | $0.0025/次 · 每页约 20 条结果 |
| [微博视频搜索](https://okdata.online/zh/apis/weibo/videos/search/) | `weibo.search.videos` | Post[] | $0.0025/次 · 每页约 10 条视频 |
| [微博视频频道](https://okdata.online/zh/apis/weibo/videos/channels/list/) | `weibo.list.video_channels` | SearchFilter[] | $0.007/次 · 每页约 95 条结果 |
| [微博视频频道的视频](https://okdata.online/zh/apis/weibo/channels/videos/list/) | `weibo.list.channel_videos` | Post[] | $0.0025/次 · 每页约 20 条视频 |
| [微博用户的音频](https://okdata.online/zh/apis/weibo/users/audios/list/) | `weibo.list.user_audios` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [微博账号的超话](https://okdata.online/zh/apis/weibo/users/super_topic/get/) | `weibo.get.user_super_topic` | Community | $0.0025/次 |
| [微博正在直播的直播间](https://okdata.online/zh/apis/weibo/live/rooms/list/) | `weibo.list.live_rooms` | LiveRoom[] | $0.06/次 · 每页约 50 条结果 |
| [微博直播间](https://okdata.online/zh/apis/weibo/live/rooms/get/) | `weibo.get.live_room` | LiveRoom | $0.035/次 |
| [微博头条文章](https://okdata.online/zh/apis/weibo/articles/get/) | `weibo.get.article` | Post | $0.035/次 |
| [微博今日热搜](https://okdata.online/zh/apis/weibo/trends/today/list/) | `weibo.list.today_trends` | Trend[] | $0.0025/次 · 每页约 50 条榜单 |
| [微博单条热搜记录](https://okdata.online/zh/apis/weibo/trends/get/) | `weibo.get.trend` | Topic | $0.035/次 |
| [微博每日热搜简报](https://okdata.online/zh/apis/weibo/trends/briefs/list/) | `weibo.list.trend_briefs` | Topic[] | $0.0025/次 · 每页约 20 条结果 |
| [微博话题数据](https://okdata.online/zh/apis/weibo/topics/get/) | `weibo.get.topic` | Topic | $0.035/次 |
| [微博话题走势](https://okdata.online/zh/apis/weibo/topics/history/) | `weibo.history.topic` | KeywordHistory | $0.06/次 |
| [微博关键词声量](https://okdata.online/zh/apis/weibo/keywords/metrics/) | `weibo.metrics.keyword` | Topic | $0.035/次 |
| [微博关键词走势](https://okdata.online/zh/apis/weibo/keywords/history/) | `weibo.history.keyword` | KeywordHistory | $0.06/次 |
| [微博智搜指数](https://okdata.online/zh/apis/weibo/ai_search/index/history/) | `weibo.history.ai_search_index` | KeywordHistory | $0.012/次 |
| [微博智搜相关问题](https://okdata.online/zh/apis/weibo/questions/related/) | `weibo.related.questions` | KeywordRelated[] | $0.0025/次 · 每页约 3 条结果 |

## 适合做什么

- 口碑分析: `weibo.search.posts`, `weibo.list.post_comments`, `weibo.list.comment_replies`, `weibo.list.post_reposts`, `weibo.search.post_timerange`, `weibo.ai_answers.get`, `weibo.search.images`, `weibo.get.user_super_topic`, `weibo.metrics.keyword`, `weibo.history.keyword`
- 热点研究: `weibo.search.posts`, `weibo.list.trends`, `weibo.search.topics`, `weibo.search.post_timerange`, `weibo.hotspots.list`, `weibo.ai_answers.get`, `weibo.trending.posts`, `weibo.list.home_posts`, `weibo.list.featured_videos`, `weibo.related.keywords`, `weibo.search.videos`, `weibo.list.video_channels`, `weibo.list.channel_videos`, `weibo.list.live_rooms`, `weibo.list.today_trends`, `weibo.get.trend`, `weibo.list.trend_briefs`, `weibo.get.topic`, `weibo.history.topic`, `weibo.metrics.keyword`, `weibo.history.keyword`, `weibo.history.ai_search_index`, `weibo.related.questions`
- 竞品监控: `weibo.get.user`, `weibo.get.post`, `weibo.list.user_posts`, `weibo.search.users`, `weibo.users.videos.list`, `weibo.list.post_reposts`, `weibo.search.user_posts`, `weibo.list.user_articles`, `weibo.get.live_room`, `weibo.get.article`, `weibo.metrics.keyword`, `weibo.history.keyword`
- 找博主: `weibo.get.user`, `weibo.search.users`, `weibo.list.user_collections`, `weibo.list.collection_videos`, `weibo.list.user_photos`, `weibo.list.user_audios`, `weibo.get.user_super_topic`, `weibo.list.live_rooms`, `weibo.get.live_room`
- 内容调研: `weibo.get.post`, `weibo.list.user_posts`, `weibo.users.videos.list`, `weibo.videos.transcript.get`, `weibo.search.topics`, `weibo.get.post_media`, `weibo.search.user_posts`, `weibo.trending.posts`, `weibo.list.user_articles`, `weibo.list.collection_videos`, `weibo.list.home_posts`, `weibo.list.featured_videos`, `weibo.related.keywords`, `weibo.search.images`, `weibo.search.videos`, `weibo.list.video_channels`, `weibo.list.channel_videos`, `weibo.list.user_audios`, `weibo.get.article`, `weibo.list.trend_briefs`, `weibo.get.topic`, `weibo.history.topic`, `weibo.related.questions`
- 视频转文字: `weibo.videos.transcript.get`
