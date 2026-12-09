# YouTube API

> 视频、评论和字幕。

网页版：https://okdata.online/zh/apis/youtube/

15 个接口，每次 $0.0013 到 $0.004。地区：海外。不需要YouTube账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [YouTube 视频搜索](https://okdata.online/zh/apis/youtube/videos/search/) | `youtube.videos.search` | Post[] | $0.004/次 · 每页约 20 条视频 |
| [YouTube 视频详情](https://okdata.online/zh/apis/youtube/videos/get/) | `youtube.videos.get` | Post | $0.002/次 |
| [YouTube 视频评论](https://okdata.online/zh/apis/youtube/videos/comments/list/) | `youtube.videos.comments.list` | Comment[] | $0.002/次 · 每页约 20 条评论 |
| [YouTube 视频字幕](https://okdata.online/zh/apis/youtube/videos/transcript/get/) | `youtube.videos.transcript.get` | Transcript | $0.004/次 |
| [YouTube 评论回复](https://okdata.online/zh/apis/youtube/comments/replies/list/) | `youtube.comments.replies.list` | Comment[] | $0.002/次 · 每页约 10 条评论 |
| [YouTube 频道帖子](https://okdata.online/zh/apis/youtube/channels/posts/list/) | `youtube.channels.posts.list` | Post[] | $0.004/次 · 每页约 10 条帖子 |
| [YouTube 帖子详情](https://okdata.online/zh/apis/youtube/posts/get/) | `youtube.posts.get` | Post | $0.002/次 |
| [YouTube 频道资料](https://okdata.online/zh/apis/youtube/channels/get/) | `youtube.channels.get` | Account | $0.004/次 |
| [YouTube 频道搜索](https://okdata.online/zh/apis/youtube/channels/search/) | `youtube.channels.search` | Account[] | $0.004/次 · 每页约 20 个账号 |
| [YouTube 频道视频](https://okdata.online/zh/apis/youtube/channels/videos/list/) | `youtube.channels.videos.list` | Post[] | $0.002/次 · 每页约 30 条视频 |
| [YouTube Shorts 搜索](https://okdata.online/zh/apis/youtube/shorts/search/) | `youtube.shorts.search` | Post[] | $0.0018/次 · 每页约 50 条帖子 |
| [YouTube 频道播放列表](https://okdata.online/zh/apis/youtube/channels/playlists/list/) | `youtube.channels.playlists.list` | ChannelsCollection[] | $0.0013/次 · 每页约 30 条结果 |
| [YouTube 播放列表视频](https://okdata.online/zh/apis/youtube/playlists/videos/list/) | `youtube.playlists.videos.list` | Post[] | $0.0013/次 · 每页约 100 条视频 |
| [YouTube 相关视频](https://okdata.online/zh/apis/youtube/videos/related/list/) | `youtube.videos.related.list` | Post[] | $0.0013/次 · 每页约 20 条帖子 |
| [YouTube 搜索联想词](https://okdata.online/zh/apis/youtube/suggestions/list/) | `youtube.suggestions.list` | Trend[] | $0.0013/次 · 每页约 14 条榜单 |

## 适合做什么

- 内容调研: `youtube.videos.search`, `youtube.videos.transcript.get`, `youtube.channels.posts.list`, `youtube.posts.get`, `youtube.channels.videos.list`, `youtube.shorts.search`, `youtube.channels.playlists.list`, `youtube.playlists.videos.list`, `youtube.videos.related.list`, `youtube.suggestions.list`
- 竞品监控: `youtube.videos.get`, `youtube.channels.posts.list`, `youtube.posts.get`, `youtube.channels.get`, `youtube.channels.search`, `youtube.channels.videos.list`, `youtube.channels.playlists.list`, `youtube.videos.related.list`
- 口碑分析: `youtube.videos.comments.list`, `youtube.comments.replies.list`
- 视频转文字: `youtube.videos.transcript.get`
- 找博主: `youtube.channels.get`, `youtube.channels.search`
- 热点研究: `youtube.shorts.search`, `youtube.suggestions.list`
