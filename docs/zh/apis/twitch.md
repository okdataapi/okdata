# Twitch API

> 直播平台：主播此刻是否在直播，以及在线人数、直播标题、游戏分类和开播时间；还有单个剪辑的播放量和可播放链接。

网页版：https://okdata.online/zh/apis/twitch/

6 个接口，每次 $0.0035 到 $0.005。地区：海外。不需要Twitch账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Twitch 剪辑详情](https://okdata.online/zh/apis/twitch/clips/get/) | `twitch.clips.get` | Post | $0.005/次 |
| [Twitch 主播开播状态](https://okdata.online/zh/apis/twitch/live/users/get/) | `twitch.live.users.get` | LiveRoom | $0.005/次 |
| [Twitch 频道精彩片段](https://okdata.online/zh/apis/twitch/users/clips/list/) | `twitch.list.channel_clips` | Post[] | $0.0035/次 · 每页约 10 条帖子 |
| [Twitch 分类下的直播](https://okdata.online/zh/apis/twitch/categories/streams/list/) | `twitch.list.category_streams` | LiveRoom[] | $0.0035/次 · 每页约 10 条结果 |
| [Twitch 热门分类](https://okdata.online/zh/apis/twitch/categories/trending/) | `twitch.trending.categories` | Trend[] | $0.0035/次 · 每页约 10 条榜单 |
| [Twitch 热门直播](https://okdata.online/zh/apis/twitch/streams/trending/) | `twitch.trending.streams` | LiveRoom[] | $0.0035/次 · 每页约 10 条结果 |

## 适合做什么

- 内容调研: `twitch.clips.get`, `twitch.list.channel_clips`
- 竞品监控: `twitch.live.users.get`
- 找博主: `twitch.live.users.get`, `twitch.list.channel_clips`, `twitch.list.category_streams`, `twitch.trending.streams`
- 热点研究: `twitch.list.category_streams`, `twitch.trending.categories`, `twitch.trending.streams`
