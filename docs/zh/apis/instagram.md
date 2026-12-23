# Instagram API

> 账号、帖子和 Reels、评论、话题，以及 Reel 里说了什么。

网页版：https://okdata.online/zh/apis/instagram/

29 个接口，每次 $0.0025 到 $0.022。地区：海外。不需要Instagram账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Instagram 账号信息](https://okdata.online/zh/apis/instagram/users/get/) | `instagram.get.user` | Account | $0.005/次 |
| [Instagram 账号帖子](https://okdata.online/zh/apis/instagram/users/posts/list/) | `instagram.list.user_posts` | Post[] | $0.005/次 · 每页约 12 条帖子 |
| [Instagram 帖子详情](https://okdata.online/zh/apis/instagram/posts/get/) | `instagram.get.post` | Post | $0.005/次 |
| [Instagram 帖子评论](https://okdata.online/zh/apis/instagram/posts/comments/list/) | `instagram.list.post_comments` | Comment[] | $0.005/次 · 每页约 15 条评论 |
| [Instagram 评论回复](https://okdata.online/zh/apis/instagram/comments/replies/list/) | `instagram.list.comment_replies` | Comment[] | $0.005/次 · 每页约 15 条评论 |
| [Instagram 话题帖子](https://okdata.online/zh/apis/instagram/hashtags/posts/list/) | `instagram.list.hashtag_posts` | Post[] | $0.005/次 · 每页约 10 条帖子 |
| [Instagram 视频字幕](https://okdata.online/zh/apis/instagram/posts/transcript/get/) | `instagram.get.post_transcript` | Transcript | $0.005/次 |
| [Instagram 账号搜索](https://okdata.online/zh/apis/instagram/users/search/) | `instagram.search.users` | Account[] | $0.0025/次 · 每页约 20 个账号 |
| [Instagram 帖子/Reel 文件地址](https://okdata.online/zh/apis/instagram/posts/media/get/) | `instagram.get.post_media` | PostMedia | $0.005/次 |
| [Instagram Reels 搜索](https://okdata.online/zh/apis/instagram/reels/search/) | `instagram.search.reels` | Post[] | $0.022/次 · 每页约 20 条帖子 |
| [Instagram 话题搜索](https://okdata.online/zh/apis/instagram/hashtags/search/) | `instagram.hashtags.search` | Topic[] | $0.005/次 · 每页约 55 条结果 |
| [Instagram 地点帖子](https://okdata.online/zh/apis/instagram/locations/posts/list/) | `instagram.list.location_posts` | Post[] | $0.0025/次 · 每页约 12 条帖子 |
| [Instagram 地点详情](https://okdata.online/zh/apis/instagram/locations/get/) | `instagram.get.location` | Place | $0.0025/次 |
| [Instagram 相似账号](https://okdata.online/zh/apis/instagram/users/related/) | `instagram.related.users` | Account[] | $0.005/次 · 每页约 80 个账号 |
| [Instagram 账号快拍](https://okdata.online/zh/apis/instagram/users/stories/list/) | `instagram.list.user_stories` | Post[] | $0.005/次 · 每页约 10 条帖子 |
| [Instagram 账号被标记的帖子](https://okdata.online/zh/apis/instagram/users/tagged_posts/list/) | `instagram.list.user_tagged_posts` | Post[] | $0.005/次 · 每页约 20 条帖子 |
| [Instagram 同音乐 Reels](https://okdata.online/zh/apis/instagram/music/reels/list/) | `instagram.list.audio_reels` | Post[] | $0.0025/次 · 每页约 12 条帖子 |
| [Instagram 推荐 Reels](https://okdata.online/zh/apis/instagram/reels/recommended/list/) | `instagram.list.recommended_reels` | Post[] | $0.0025/次 · 每页约 10 条帖子 |
| [Instagram 账号转发](https://okdata.online/zh/apis/instagram/users/reposts/list/) | `instagram.list.user_reposts` | Post[] | $0.0025/次 · 每页约 12 条帖子 |
| [Instagram 精选快拍](https://okdata.online/zh/apis/instagram/users/highlights/list/) | `instagram.list.user_highlights` | ChannelsCollection[] | $0.0035/次 · 每页约 10 条结果 |
| [Instagram 精选里的快拍](https://okdata.online/zh/apis/instagram/highlights/stories/list/) | `instagram.list.highlight_stories` | Post[] | $0.0025/次 · 每页约 10 条帖子 |
| [Instagram 国家下的城市](https://okdata.online/zh/apis/instagram/cities/list/) | `instagram.list.cities` | Place[] | $0.0025/次 · 每页约 96 条结果 |
| [Instagram 城市里的地点](https://okdata.online/zh/apis/instagram/cities/locations/list/) | `instagram.list.city_locations` | Place[] | $0.0025/次 · 每页约 96 条结果 |
| [Instagram 附近的地点](https://okdata.online/zh/apis/instagram/locations/related/) | `instagram.related.locations` | Place[] | $0.0025/次 · 每页约 20 条结果 |
| [Instagram 地点搜索](https://okdata.online/zh/apis/instagram/locations/search/) | `instagram.search.locations` | Place[] | $0.005/次 · 每页约 30 条结果 |
| [Instagram 音乐搜索](https://okdata.online/zh/apis/instagram/music/search/) | `instagram.search.music` | Music[] | $0.005/次 · 每页约 10 条结果 |
| [Instagram 探索页内容](https://okdata.online/zh/apis/instagram/explore/posts/list/) | `instagram.list.explore_posts` | Post[] | $0.0025/次 · 每页约 12 条帖子 |
| [Instagram 账号互动数据](https://okdata.online/zh/apis/instagram/users/metrics/) | `instagram.metrics.user` | Account | $0.0025/次 |
| [Instagram 帖子搜索](https://okdata.online/zh/apis/instagram/posts/search/) | `instagram.search.posts` | Post[] | $0.022/次 · 每页约 20 条帖子 |

## 适合做什么

- 找博主: `instagram.get.user`, `instagram.search.users`, `instagram.search.reels`, `instagram.related.users`, `instagram.list.user_tagged_posts`, `instagram.metrics.user`, `instagram.search.posts`
- 竞品监控: `instagram.get.user`, `instagram.list.user_posts`, `instagram.get.post`, `instagram.search.users`, `instagram.list.location_posts`, `instagram.related.users`, `instagram.list.user_stories`, `instagram.list.user_reposts`, `instagram.list.user_highlights`, `instagram.metrics.user`
- 内容调研: `instagram.list.user_posts`, `instagram.get.post`, `instagram.list.hashtag_posts`, `instagram.get.post_transcript`, `instagram.get.post_media`, `instagram.search.reels`, `instagram.hashtags.search`, `instagram.list.user_stories`, `instagram.list.audio_reels`, `instagram.list.recommended_reels`, `instagram.list.user_reposts`, `instagram.list.user_highlights`, `instagram.list.highlight_stories`, `instagram.list.cities`, `instagram.list.city_locations`, `instagram.related.locations`, `instagram.search.locations`, `instagram.search.music`, `instagram.list.explore_posts`, `instagram.search.posts`
- 口碑分析: `instagram.list.post_comments`, `instagram.list.comment_replies`, `instagram.list.location_posts`, `instagram.get.location`, `instagram.list.user_tagged_posts`
- 热点研究: `instagram.list.hashtag_posts`, `instagram.hashtags.search`, `instagram.list.audio_reels`, `instagram.list.recommended_reels`, `instagram.search.music`, `instagram.list.explore_posts`
- 视频转文字: `instagram.get.post_transcript`
