# Twitch API

> 直播平台：主播此刻是否在直播，以及在线人数、直播标题、游戏分类和开播时间；还有单个剪辑的播放量和可播放链接。

网页版：https://okdata.online/zh/apis/twitch/

2 个接口，每次 $0.005。地区：海外。不需要Twitch账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Twitch 剪辑详情](https://okdata.online/zh/apis/twitch/clips/get/) | `twitch.clips.get` | Post | $0.005/次 |
| [Twitch 主播开播状态](https://okdata.online/zh/apis/twitch/live/users/get/) | `twitch.live.users.get` | LiveRoom | $0.005/次 |

## 适合做什么

- 内容调研: `twitch.clips.get`
- 竞品监控: `twitch.live.users.get`
- 找博主: `twitch.live.users.get`
