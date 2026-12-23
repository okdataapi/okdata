# 微博 API

> 微博、账号和热搜。

网页版：https://okdata.online/zh/apis/weibo/

26 个接口，每次 $0.0025 到 $0.06。地区：中国大陆。不需要微博账号或 Cookie。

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

## 适合做什么

- 口碑分析: `weibo.search.posts`, `weibo.list.post_comments`, `weibo.list.comment_replies`, `weibo.list.post_reposts`, `weibo.search.post_timerange`, `weibo.ai_answers.get`, `weibo.search.images`
- 热点研究: `weibo.search.posts`, `weibo.list.trends`, `weibo.search.topics`, `weibo.search.post_timerange`, `weibo.hotspots.list`, `weibo.ai_answers.get`, `weibo.trending.posts`, `weibo.list.home_posts`, `weibo.list.featured_videos`, `weibo.related.keywords`
- 竞品监控: `weibo.get.user`, `weibo.get.post`, `weibo.list.user_posts`, `weibo.search.users`, `weibo.users.videos.list`, `weibo.list.post_reposts`, `weibo.search.user_posts`, `weibo.list.user_articles`
- 找博主: `weibo.get.user`, `weibo.search.users`, `weibo.list.user_collections`, `weibo.list.collection_videos`, `weibo.list.user_photos`
- 内容调研: `weibo.get.post`, `weibo.list.user_posts`, `weibo.users.videos.list`, `weibo.videos.transcript.get`, `weibo.search.topics`, `weibo.get.post_media`, `weibo.search.user_posts`, `weibo.trending.posts`, `weibo.list.user_articles`, `weibo.list.collection_videos`, `weibo.list.home_posts`, `weibo.list.featured_videos`, `weibo.related.keywords`, `weibo.search.images`
- 视频转文字: `weibo.videos.transcript.get`
