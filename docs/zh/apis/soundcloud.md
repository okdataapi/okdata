# SoundCloud API

> 独立音乐人的音乐和音频平台：音轨搜索和详情（含播放、点赞、转发），以及创作者资料。

网页版：https://okdata.online/zh/apis/soundcloud/

4 个接口，每次 $0.0035。地区：海外。不需要SoundCloud账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [SoundCloud 音轨搜索](https://okdata.online/zh/apis/soundcloud/tracks/search/) | `soundcloud.tracks.search` | Music[] | $0.0035/次 · 每页约 20 条结果 |
| [SoundCloud 音轨详情](https://okdata.online/zh/apis/soundcloud/tracks/get/) | `soundcloud.tracks.get` | Music | $0.0035/次 |
| [SoundCloud 创作者资料](https://okdata.online/zh/apis/soundcloud/users/get/) | `soundcloud.users.get` | Account | $0.0035/次 |
| [SoundCloud 播放列表搜索](https://okdata.online/zh/apis/soundcloud/playlists/search/) | `soundcloud.search.playlists` | Music[] | $0.0035/次 · 每页约 20 条结果 |

## 适合做什么

- 热点研究: `soundcloud.tracks.search`
- 内容调研: `soundcloud.tracks.search`, `soundcloud.tracks.get`, `soundcloud.search.playlists`
- 竞品监控: `soundcloud.tracks.get`, `soundcloud.users.get`
- 找博主: `soundcloud.users.get`, `soundcloud.search.playlists`
