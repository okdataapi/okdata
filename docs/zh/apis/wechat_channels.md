# 微信视频号 API

> 视频号的视频、账号、评论、直播和回放，不用扫码。

网页版：https://okdata.online/zh/apis/wechat_channels/

21 个接口，每次 $0.022 到 $0.19。地区：中国大陆。不需要微信视频号账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [视频号视频搜索](https://okdata.online/zh/apis/wechat_channels/videos/search/) | `wechat_channels.search.videos` | Post[] | $0.022/次 · 每页约 10 条视频 |
| [视频号账号搜索](https://okdata.online/zh/apis/wechat_channels/users/search/) | `wechat_channels.search.users` | Account[] | $0.022/次 · 每页约 1 个账号 |
| [视频号账号信息](https://okdata.online/zh/apis/wechat_channels/users/get/) | `wechat_channels.get.user` | Account | $0.022/次 |
| [视频号账号作品](https://okdata.online/zh/apis/wechat_channels/users/videos/list/) | `wechat_channels.list.user_videos` | Post[] | $0.045/次 · 每页约 15 条视频 |
| [视频号作品详情](https://okdata.online/zh/apis/wechat_channels/videos/get/) | `wechat_channels.get.video` | Post | $0.022/次 |
| [视频号作品评论](https://okdata.online/zh/apis/wechat_channels/videos/comments/list/) | `wechat_channels.list.video_comments` | Comment[] | $0.022/次 · 每页约 25 条评论 |
| [视频号评论回复](https://okdata.online/zh/apis/wechat_channels/comments/replies/list/) | `wechat_channels.list.comment_replies` | Comment[] | $0.022/次 · 每页约 20 条评论 |
| [视频号直播回放](https://okdata.online/zh/apis/wechat_channels/users/live_replays/list/) | `wechat_channels.list.user_live_replays` | Post[] | $0.022/次 · 每页约 48 条帖子 |
| [视频号作品分享链接](https://okdata.online/zh/apis/wechat_channels/videos/share_link/get/) | `wechat_channels.get.video_share_link` | ChannelsShareLink | $0.022/次 |
| [视频号账号合集](https://okdata.online/zh/apis/wechat_channels/users/collections/list/) | `wechat_channels.list.user_collections` | ChannelsCollection[] | $0.022/次 · 每页约 7 条结果 |
| [视频号合集视频](https://okdata.online/zh/apis/wechat_channels/collections/videos/list/) | `wechat_channels.list.collection_videos` | Post[] | $0.022/次 · 每页约 20 条视频 |
| [视频号作品互动数据](https://okdata.online/zh/apis/wechat_channels/videos/metrics/) | `wechat_channels.metrics.video` | Post | $0.022/次 |
| [互选视频号达人详情](https://okdata.online/zh/apis/wechat_channels/huxuan/creators/get/) | `wechat_channels.huxuan.creators.get` | Creator | $0.095/次 |
| [互选视频号达人作品](https://okdata.online/zh/apis/wechat_channels/huxuan/creators/videos/list/) | `wechat_channels.huxuan.creators.videos.list` | Post[] | $0.19/次 · 每页约 20 条视频 |
| [互选视频号视频数据](https://okdata.online/zh/apis/wechat_channels/huxuan/videos/get/) | `wechat_channels.huxuan.videos.get` | Post | $0.095/次 |
| [互选视频号热门内容](https://okdata.online/zh/apis/wechat_channels/huxuan/videos/trending/) | `wechat_channels.huxuan.videos.trending` | Post[] | $0.095/次 · 每页约 48 条视频 |
| [视频号开播状态](https://okdata.online/zh/apis/wechat_channels/live/users/get/) | `wechat_channels.live.users.get` | LiveRoom | $0.022/次 |
| [视频号直播间详情](https://okdata.online/zh/apis/wechat_channels/live/rooms/get/) | `wechat_channels.live.rooms.get` | LiveRoom | $0.022/次 |
| [视频号号内搜索](https://okdata.online/zh/apis/wechat_channels/users/videos/search/) | `wechat_channels.search.user_videos` | Post[] | $0.022/次 · 每页约 20 条视频 |
| [视频号视频文件地址](https://okdata.online/zh/apis/wechat_channels/videos/media/get/) | `wechat_channels.get.video_media` | PostMedia | $0.022/次 |
| [视频号视频转文字](https://okdata.online/zh/apis/wechat_channels/videos/transcript/get/) | `wechat_channels.get.video_transcript` | Transcript | $0.19/次 |

## 适合做什么

- 内容调研: `wechat_channels.search.videos`, `wechat_channels.list.user_videos`, `wechat_channels.get.video`, `wechat_channels.list.user_live_replays`, `wechat_channels.get.video_share_link`, `wechat_channels.list.user_collections`, `wechat_channels.list.collection_videos`, `wechat_channels.metrics.video`, `wechat_channels.huxuan.creators.videos.list`, `wechat_channels.huxuan.videos.get`, `wechat_channels.huxuan.videos.trending`, `wechat_channels.search.user_videos`, `wechat_channels.get.video_media`, `wechat_channels.get.video_transcript`
- 竞品监控: `wechat_channels.search.videos`, `wechat_channels.search.users`, `wechat_channels.get.user`, `wechat_channels.list.user_videos`, `wechat_channels.get.video`, `wechat_channels.list.user_live_replays`, `wechat_channels.list.user_collections`, `wechat_channels.list.collection_videos`, `wechat_channels.metrics.video`, `wechat_channels.live.users.get`, `wechat_channels.live.rooms.get`, `wechat_channels.search.user_videos`
- 找博主: `wechat_channels.search.users`, `wechat_channels.get.user`, `wechat_channels.huxuan.creators.get`, `wechat_channels.huxuan.creators.videos.list`
- 口碑分析: `wechat_channels.list.video_comments`, `wechat_channels.list.comment_replies`
- 热点研究: `wechat_channels.huxuan.videos.trending`
- 视频转文字: `wechat_channels.get.video_transcript`
