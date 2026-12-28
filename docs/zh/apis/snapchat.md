# Snapchat API

> 公开创作者资料（含订阅数）、创作者公开快拍和精选里的快拍，以及带播放和分享数的 Spotlight 视频。

网页版：https://okdata.online/zh/apis/snapchat/

5 个接口，每次 $0.0035 到 $0.005。地区：海外。不需要Snapchat账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Snapchat 创作者资料](https://okdata.online/zh/apis/snapchat/users/get/) | `snapchat.get.user` | Account | $0.0035/次 |
| [Snapchat 公开快拍](https://okdata.online/zh/apis/snapchat/users/stories/list/) | `snapchat.list.user_stories` | Post[] | $0.0035/次 · 每页约 50 条帖子 |
| [Snapchat 精选快拍](https://okdata.online/zh/apis/snapchat/users/highlights/list/) | `snapchat.list.user_highlights` | Post[] | $0.0035/次 · 每页约 32 条帖子 |
| [Snapchat 创作者 Spotlight 视频](https://okdata.online/zh/apis/snapchat/users/videos/list/) | `snapchat.list.user_videos` | Post[] | $0.005/次 · 每页约 20 条视频 |
| [Snapchat Spotlight 视频详情](https://okdata.online/zh/apis/snapchat/videos/get/) | `snapchat.get.video` | Post | $0.0035/次 |

## 适合做什么

- 找博主: `snapchat.get.user`, `snapchat.list.user_videos`
- 竞品监控: `snapchat.get.user`, `snapchat.list.user_stories`, `snapchat.list.user_highlights`
- 内容调研: `snapchat.list.user_stories`, `snapchat.list.user_highlights`, `snapchat.list.user_videos`, `snapchat.get.video`
