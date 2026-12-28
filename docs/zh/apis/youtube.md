# YouTube API

> 视频、评论和字幕，热门 Shorts、话题标签页和频道内搜索，直播观看最多的游戏及其直播，以及 YouTube Music 排行榜和新发行。

网页版：https://okdata.online/zh/apis/youtube/

26 个接口，每次 $0.0025 到 $0.06。地区：海外。不需要YouTube账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [YouTube 视频搜索](https://okdata.online/zh/apis/youtube/videos/search/) | `youtube.search.videos` | Post[] | $0.005/次 · 每页约 20 条视频 |
| [YouTube 视频详情](https://okdata.online/zh/apis/youtube/videos/get/) | `youtube.get.video` | Post | $0.005/次 |
| [YouTube 视频评论](https://okdata.online/zh/apis/youtube/videos/comments/list/) | `youtube.list.video_comments` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [YouTube 视频字幕](https://okdata.online/zh/apis/youtube/videos/transcript/get/) | `youtube.get.video_transcript` | Transcript | $0.005/次 |
| [YouTube 评论回复](https://okdata.online/zh/apis/youtube/comments/replies/list/) | `youtube.list.comment_replies` | Comment[] | $0.0025/次 · 每页约 10 条评论 |
| [YouTube 频道帖子](https://okdata.online/zh/apis/youtube/channels/posts/list/) | `youtube.list.channel_posts` | Post[] | $0.005/次 · 每页约 10 条帖子 |
| [YouTube 帖子详情](https://okdata.online/zh/apis/youtube/posts/get/) | `youtube.get.post` | Post | $0.0025/次 |
| [YouTube 频道资料](https://okdata.online/zh/apis/youtube/channels/get/) | `youtube.get.channel` | Account | $0.005/次 |
| [YouTube 频道搜索](https://okdata.online/zh/apis/youtube/channels/search/) | `youtube.search.channels` | Account[] | $0.005/次 · 每页约 20 个账号 |
| [YouTube 频道视频](https://okdata.online/zh/apis/youtube/channels/videos/list/) | `youtube.list.channel_videos` | Post[] | $0.0025/次 · 每页约 30 条视频 |
| [YouTube Shorts 搜索](https://okdata.online/zh/apis/youtube/shorts/search/) | `youtube.shorts.search` | Post[] | $0.0025/次 · 每页约 50 条帖子 |
| [YouTube 频道播放列表](https://okdata.online/zh/apis/youtube/channels/playlists/list/) | `youtube.channels.playlists.list` | ChannelsCollection[] | $0.0025/次 · 每页约 30 条结果 |
| [YouTube 播放列表视频](https://okdata.online/zh/apis/youtube/playlists/videos/list/) | `youtube.playlists.videos.list` | Post[] | $0.0025/次 · 每页约 100 条视频 |
| [YouTube 相关视频](https://okdata.online/zh/apis/youtube/videos/related/list/) | `youtube.videos.related.list` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [YouTube 搜索联想词](https://okdata.online/zh/apis/youtube/suggestions/list/) | `youtube.suggestions.list` | Trend[] | $0.0025/次 · 每页约 14 条榜单 |
| [YouTube 频道直播](https://okdata.online/zh/apis/youtube/channels/lives/list/) | `youtube.list.channel_lives` | Post[] | $0.0025/次 · 每页约 30 条帖子 |
| [YouTube 频道帖子评论](https://okdata.online/zh/apis/youtube/posts/comments/list/) | `youtube.list.post_comments` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [YouTube 频道帖子评论回复](https://okdata.online/zh/apis/youtube/posts/comments/replies/list/) | `youtube.list.post_comment_replies` | Comment[] | $0.0025/次 · 每页约 10 条评论 |
| [YouTube 推荐 Shorts](https://okdata.online/zh/apis/youtube/shorts/recommended/list/) | `youtube.list.recommended_shorts` | Post[] | $0.0025/次 · 每页约 10 条帖子 |
| [YouTube 热门游戏](https://okdata.online/zh/apis/youtube/games/trending/) | `youtube.trending.games` | Trend[] | $0.06/次 · 每页约 50 条榜单 |
| [YouTube 游戏正在直播](https://okdata.online/zh/apis/youtube/games/lives/list/) | `youtube.list.game_lives` | LiveRoom[] | $0.06/次 · 每页约 50 条结果 |
| [YouTube Music 排行榜](https://okdata.online/zh/apis/youtube/music/charts/list/) | `youtube.list.music_charts` | ChannelsCollection[] | $0.06/次 · 每页约 20 条结果 |
| [YouTube Music 新发行](https://okdata.online/zh/apis/youtube/music/releases/list/) | `youtube.list.music_releases` | Music[] | $0.06/次 · 每页约 50 条结果 |
| [YouTube 话题标签视频](https://okdata.online/zh/apis/youtube/hashtags/videos/list/) | `youtube.list.hashtag_videos` | Post[] | $0.0025/次 · 每页约 36 条视频 |
| [YouTube 频道内搜索](https://okdata.online/zh/apis/youtube/channels/videos/search/) | `youtube.search.channel_videos` | Post[] | $0.0025/次 · 每页约 30 条视频 |
| [YouTube 热门 Shorts](https://okdata.online/zh/apis/youtube/shorts/trending/) | `youtube.trending.shorts` | Post[] | $0.005/次 · 每页约 35 条帖子 |

## 适合做什么

- 内容调研: `youtube.search.videos`, `youtube.get.video_transcript`, `youtube.list.channel_posts`, `youtube.get.post`, `youtube.list.channel_videos`, `youtube.shorts.search`, `youtube.channels.playlists.list`, `youtube.playlists.videos.list`, `youtube.videos.related.list`, `youtube.suggestions.list`, `youtube.list.channel_lives`, `youtube.list.recommended_shorts`, `youtube.list.music_charts`, `youtube.list.music_releases`, `youtube.list.hashtag_videos`, `youtube.search.channel_videos`, `youtube.trending.shorts`
- 竞品监控: `youtube.get.video`, `youtube.list.channel_posts`, `youtube.get.post`, `youtube.get.channel`, `youtube.search.channels`, `youtube.list.channel_videos`, `youtube.channels.playlists.list`, `youtube.videos.related.list`, `youtube.list.channel_lives`, `youtube.search.channel_videos`
- 口碑分析: `youtube.list.video_comments`, `youtube.list.comment_replies`, `youtube.list.post_comments`, `youtube.list.post_comment_replies`
- 视频转文字: `youtube.get.video_transcript`
- 找博主: `youtube.get.channel`, `youtube.search.channels`, `youtube.list.game_lives`
- 热点研究: `youtube.shorts.search`, `youtube.suggestions.list`, `youtube.list.recommended_shorts`, `youtube.trending.games`, `youtube.list.game_lives`, `youtube.list.music_charts`, `youtube.list.music_releases`, `youtube.list.hashtag_videos`, `youtube.trending.shorts`
