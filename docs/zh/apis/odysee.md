# Odysee API

> 基于 LBRY 网络的视频平台：标签或分类下的视频、视频搜索、热门视频、某个频道的上传、单个视频及其相关视频、频道搜索和正在直播的频道，带播放量、时长、语言和标签。

网页版：https://okdata.online/zh/apis/odysee/

9 个接口，每次 $0.0025 到 $0.075。地区：海外。不需要Odysee账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Odysee 标签视频](https://okdata.online/zh/apis/odysee/tags/videos/list/) | `odysee.list.tag_videos` | Post[] | $0.0035/次 · 每页约 20 条视频 |
| [Odysee 视频搜索](https://okdata.online/zh/apis/odysee/videos/search/) | `odysee.search.videos` | Post[] | $0.0035/次 · 每页约 20 条视频 |
| [Odysee 热门视频](https://okdata.online/zh/apis/odysee/videos/trending/) | `odysee.trending.videos` | Post[] | $0.0035/次 · 每页约 20 条视频 |
| [Odysee 频道视频](https://okdata.online/zh/apis/odysee/channels/videos/list/) | `odysee.list.channel_videos` | Post[] | $0.075/次 · 每页约 20 条视频 |
| [Odysee 分类视频](https://okdata.online/zh/apis/odysee/categories/videos/list/) | `odysee.list.category_videos` | Post[] | $0.028/次 · 每页约 20 条视频 |
| [Odysee 频道搜索](https://okdata.online/zh/apis/odysee/channels/search/) | `odysee.search.channels` | Account[] | $0.028/次 · 每页约 20 个账号 |
| [Odysee 正在直播](https://okdata.online/zh/apis/odysee/streams/trending/) | `odysee.trending.streams` | LiveRoom[] | $0.028/次 · 每页约 20 条结果 |
| [Odysee 相关视频](https://okdata.online/zh/apis/odysee/videos/related/) | `odysee.related.videos` | Post[] | $0.045/次 · 每页约 30 条视频 |
| [Odysee 视频详情](https://okdata.online/zh/apis/odysee/videos/get/) | `odysee.get.video` | Post | $0.0025/次 |

## 适合做什么

- 内容调研: `odysee.list.tag_videos`, `odysee.search.videos`, `odysee.list.channel_videos`, `odysee.list.category_videos`, `odysee.related.videos`, `odysee.get.video`
- 热点研究: `odysee.list.tag_videos`, `odysee.trending.videos`, `odysee.list.category_videos`, `odysee.trending.streams`
- 竞品监控: `odysee.list.channel_videos`, `odysee.get.video`
- 找博主: `odysee.search.channels`, `odysee.trending.streams`
