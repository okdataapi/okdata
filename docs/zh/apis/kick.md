# Kick API

> 直播平台：频道此刻是否在直播（含观看人数、标题和分类）、频道粉丝数，以及按链接取直播回放和剪辑。

网页版：https://okdata.online/zh/apis/kick/

4 个接口，每次 $0.005。地区：海外。不需要Kick账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Kick 主播开播状态](https://okdata.online/zh/apis/kick/live/users/get/) | `kick.get.user_live` | LiveRoom | $0.005/次 |
| [Kick 频道粉丝数](https://okdata.online/zh/apis/kick/users/get/) | `kick.get.user` | Account | $0.005/次 |
| [Kick 直播回放](https://okdata.online/zh/apis/kick/videos/get/) | `kick.get.video` | Post | $0.005/次 |
| [Kick 剪辑](https://okdata.online/zh/apis/kick/clips/get/) | `kick.get.clip` | Post | $0.005/次 |

## 适合做什么

- 竞品监控: `kick.get.user_live`, `kick.get.user`
- 找博主: `kick.get.user_live`, `kick.get.user`
- 内容调研: `kick.get.video`, `kick.get.clip`
