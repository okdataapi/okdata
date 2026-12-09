# Spotify API

> 全球最大的音乐流媒体平台：歌曲搜索、带总播放量的歌曲详情，以及带月听众和热门歌曲的歌手资料。

网页版：https://okdata.online/zh/apis/spotify/

3 个接口，每次 $0.003。地区：海外。不需要Spotify账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Spotify 歌曲搜索](https://okdata.online/zh/apis/spotify/tracks/search/) | `spotify.tracks.search` | Music[] | $0.003/次 · 每页约 20 条结果 |
| [Spotify 歌曲详情](https://okdata.online/zh/apis/spotify/tracks/get/) | `spotify.tracks.get` | Music | $0.003/次 |
| [Spotify 歌手资料](https://okdata.online/zh/apis/spotify/artists/get/) | `spotify.artists.get` | Account | $0.003/次 |

## 适合做什么

- 热点研究: `spotify.tracks.search`
- 内容调研: `spotify.tracks.search`, `spotify.tracks.get`
- 竞品监控: `spotify.tracks.get`, `spotify.artists.get`
- 找博主: `spotify.artists.get`
