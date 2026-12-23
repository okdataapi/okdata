# Odysee API

> 基于 LBRY 网络的视频平台：标签下的视频、视频搜索、热门视频和某个频道的上传，带播放量、时长、语言和标签。

网页版：https://okdata.online/zh/apis/odysee/

4 个接口，每次 $0.0035 到 $0.075。地区：海外。不需要Odysee账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Odysee 标签视频](https://okdata.online/zh/apis/odysee/tags/videos/list/) | `odysee.list.tag_videos` | Post[] | $0.0035/次 · 每页约 20 条视频 |
| [Odysee 视频搜索](https://okdata.online/zh/apis/odysee/videos/search/) | `odysee.search.videos` | Post[] | $0.0035/次 · 每页约 20 条视频 |
| [Odysee 热门视频](https://okdata.online/zh/apis/odysee/videos/trending/) | `odysee.trending.videos` | Post[] | $0.0035/次 · 每页约 20 条视频 |
| [Odysee 频道视频](https://okdata.online/zh/apis/odysee/channels/videos/list/) | `odysee.list.channel_videos` | Post[] | $0.075/次 · 每页约 20 条视频 |

## 适合做什么

- 内容调研: `odysee.list.tag_videos`, `odysee.search.videos`, `odysee.list.channel_videos`
- 热点研究: `odysee.list.tag_videos`, `odysee.trending.videos`
- 竞品监控: `odysee.list.channel_videos`
