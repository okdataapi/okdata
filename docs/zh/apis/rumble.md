# Rumble API

> 视频平台：单个视频（播放量、投票、评论数和时长）、视频搜索、某个时间段的热门榜、频道的视频和主页，以及视频评论。

网页版：https://okdata.online/zh/apis/rumble/

6 个接口，每次 $0.0035。地区：海外。不需要Rumble账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Rumble 视频详情](https://okdata.online/zh/apis/rumble/videos/get/) | `rumble.get.video` | Post | $0.0035/次 |
| [Rumble 视频搜索](https://okdata.online/zh/apis/rumble/videos/search/) | `rumble.search.videos` | Post[] | $0.0035/次 · 每页约 10 条视频 |
| [Rumble 热门视频](https://okdata.online/zh/apis/rumble/videos/trending/) | `rumble.trending.videos` | Post[] | $0.0035/次 · 每页约 10 条视频 |
| [Rumble 频道视频](https://okdata.online/zh/apis/rumble/channels/videos/list/) | `rumble.list.channel_videos` | Post[] | $0.0035/次 · 每页约 10 条视频 |
| [Rumble 视频评论](https://okdata.online/zh/apis/rumble/videos/comments/list/) | `rumble.list.video_comments` | Comment[] | $0.0035/次 · 每页约 25 条评论 |
| [Rumble 频道主页](https://okdata.online/zh/apis/rumble/channels/get/) | `rumble.get.channel` | Account | $0.0035/次 |

## 适合做什么

- 内容调研: `rumble.get.video`, `rumble.search.videos`, `rumble.list.channel_videos`
- 竞品监控: `rumble.get.video`, `rumble.list.channel_videos`, `rumble.get.channel`
- 热点研究: `rumble.trending.videos`
- 口碑分析: `rumble.list.video_comments`
- 找博主: `rumble.get.channel`
