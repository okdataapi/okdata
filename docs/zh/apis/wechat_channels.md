# 微信视频号 API

> 视频号的视频、账号、评论、直播和回放，不用扫码。

网页版：https://okdata.online/zh/apis/wechat_channels/

19 个接口，每次 $0.015 到 $0.143。地区：中国大陆。不需要微信视频号账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [视频号视频搜索](https://okdata.online/zh/apis/wechat_channels/videos/search/) | `wechat_channels.videos.search` | Post[] | $0.02/次 · 每页约 10 条视频 |
| [视频号账号搜索](https://okdata.online/zh/apis/wechat_channels/users/search/) | `wechat_channels.users.search` | Account[] | $0.02/次 · 每页约 1 个账号 |
| [视频号账号信息](https://okdata.online/zh/apis/wechat_channels/users/get/) | `wechat_channels.users.get` | Account | $0.02/次 |
| [视频号账号作品](https://okdata.online/zh/apis/wechat_channels/users/videos/list/) | `wechat_channels.users.videos.list` | Post[] | $0.04/次 · 每页约 15 条视频 |
| [视频号作品详情](https://okdata.online/zh/apis/wechat_channels/videos/get/) | `wechat_channels.videos.get` | Post | $0.02/次 |
| [视频号作品评论](https://okdata.online/zh/apis/wechat_channels/videos/comments/list/) | `wechat_channels.videos.comments.list` | Comment[] | $0.015/次 · 每页约 25 条评论 |
| [视频号评论回复](https://okdata.online/zh/apis/wechat_channels/comments/replies/list/) | `wechat_channels.comments.replies.list` | Comment[] | $0.015/次 · 每页约 20 条评论 |
| [视频号直播回放](https://okdata.online/zh/apis/wechat_channels/users/live_replays/list/) | `wechat_channels.users.live_replays.list` | Post[] | $0.02/次 · 每页约 48 条帖子 |
| [视频号作品分享链接](https://okdata.online/zh/apis/wechat_channels/videos/share_link/get/) | `wechat_channels.videos.share_link.get` | ChannelsShareLink | $0.02/次 |
| [视频号账号合集](https://okdata.online/zh/apis/wechat_channels/users/collections/list/) | `wechat_channels.users.collections.list` | ChannelsCollection[] | $0.02/次 · 每页约 7 条结果 |
| [视频号合集视频](https://okdata.online/zh/apis/wechat_channels/collections/videos/list/) | `wechat_channels.collections.videos.list` | Post[] | $0.02/次 · 每页约 20 条视频 |
| [视频号作品互动数据](https://okdata.online/zh/apis/wechat_channels/videos/metrics/) | `wechat_channels.videos.metrics` | Post | $0.015/次 |
| [互选视频号达人搜索](https://okdata.online/zh/apis/wechat_channels/huxuan/creators/search/) | `wechat_channels.huxuan.creators.search` | Creator[] | $0.143/次 · 每页约 20 位达人 |
| [互选视频号达人详情](https://okdata.online/zh/apis/wechat_channels/huxuan/creators/get/) | `wechat_channels.huxuan.creators.get` | Creator | $0.086/次 |
| [互选视频号达人作品](https://okdata.online/zh/apis/wechat_channels/huxuan/creators/videos/list/) | `wechat_channels.huxuan.creators.videos.list` | Post[] | $0.143/次 · 每页约 20 条视频 |
| [互选视频号视频数据](https://okdata.online/zh/apis/wechat_channels/huxuan/videos/get/) | `wechat_channels.huxuan.videos.get` | Post | $0.086/次 |
| [互选视频号热门内容](https://okdata.online/zh/apis/wechat_channels/huxuan/videos/trending/) | `wechat_channels.huxuan.videos.trending` | Post[] | $0.086/次 · 每页约 48 条视频 |
| [视频号开播状态](https://okdata.online/zh/apis/wechat_channels/live/users/get/) | `wechat_channels.live.users.get` | LiveRoom | $0.02/次 |
| [视频号直播间详情](https://okdata.online/zh/apis/wechat_channels/live/rooms/get/) | `wechat_channels.live.rooms.get` | LiveRoom | $0.02/次 |

## 适合做什么

- 内容调研: `wechat_channels.videos.search`, `wechat_channels.users.videos.list`, `wechat_channels.videos.get`, `wechat_channels.users.live_replays.list`, `wechat_channels.videos.share_link.get`, `wechat_channels.users.collections.list`, `wechat_channels.collections.videos.list`, `wechat_channels.videos.metrics`, `wechat_channels.huxuan.creators.videos.list`, `wechat_channels.huxuan.videos.get`, `wechat_channels.huxuan.videos.trending`
- 竞品监控: `wechat_channels.videos.search`, `wechat_channels.users.search`, `wechat_channels.users.get`, `wechat_channels.users.videos.list`, `wechat_channels.videos.get`, `wechat_channels.users.live_replays.list`, `wechat_channels.users.collections.list`, `wechat_channels.collections.videos.list`, `wechat_channels.videos.metrics`, `wechat_channels.live.users.get`, `wechat_channels.live.rooms.get`
- 找博主: `wechat_channels.users.search`, `wechat_channels.users.get`, `wechat_channels.huxuan.creators.search`, `wechat_channels.huxuan.creators.get`, `wechat_channels.huxuan.creators.videos.list`
- 口碑分析: `wechat_channels.videos.comments.list`, `wechat_channels.comments.replies.list`
- 热点研究: `wechat_channels.huxuan.videos.trending`
