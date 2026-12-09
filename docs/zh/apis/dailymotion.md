# Dailymotion API

> 欧洲视频平台：视频搜索和详情、频道资料及其最新视频。

网页版：https://okdata.online/zh/apis/dailymotion/

5 个接口，每次 $0.003。地区：海外。不需要Dailymotion账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Dailymotion 视频搜索](https://okdata.online/zh/apis/dailymotion/videos/search/) | `dailymotion.videos.search` | Post[] | $0.003/次 · 每页约 10 条视频 |
| [Dailymotion 视频详情](https://okdata.online/zh/apis/dailymotion/videos/get/) | `dailymotion.videos.get` | Post | $0.003/次 |
| [Dailymotion 视频评论](https://okdata.online/zh/apis/dailymotion/videos/comments/list/) | `dailymotion.videos.comments.list` | Comment[] | $0.003/次 · 每页约 20 条评论 |
| [Dailymotion 频道资料](https://okdata.online/zh/apis/dailymotion/channels/get/) | `dailymotion.channels.get` | Account | $0.003/次 |
| [Dailymotion 频道视频](https://okdata.online/zh/apis/dailymotion/channels/videos/list/) | `dailymotion.channels.videos.list` | Post[] | $0.003/次 · 每页约 20 条视频 |

## 适合做什么

- 内容调研: `dailymotion.videos.search`, `dailymotion.videos.get`, `dailymotion.channels.videos.list`
- 热点研究: `dailymotion.videos.search`
- 竞品监控: `dailymotion.videos.get`, `dailymotion.channels.get`, `dailymotion.channels.videos.list`
- 口碑分析: `dailymotion.videos.comments.list`
- 找博主: `dailymotion.channels.get`
