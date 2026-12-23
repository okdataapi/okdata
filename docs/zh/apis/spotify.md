# Spotify API

> 全球最大的音乐流媒体平台：歌曲搜索、带总播放量的歌曲详情，以及带月听众和热门歌曲的歌手资料。

网页版：https://okdata.online/zh/apis/spotify/

8 个接口，每次 $0.0025 到 $0.0035。地区：海外。不需要Spotify账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Spotify 歌曲搜索](https://okdata.online/zh/apis/spotify/tracks/search/) | `spotify.tracks.search` | Music[] | $0.0035/次 · 每页约 20 条结果 |
| [Spotify 歌曲详情](https://okdata.online/zh/apis/spotify/tracks/get/) | `spotify.tracks.get` | Music | $0.0035/次 |
| [Spotify 歌词](https://okdata.online/zh/apis/spotify/tracks/lyrics/get/) | `spotify.get.track_lyrics` | Transcript | $0.0025/次 |
| [Spotify 歌手资料](https://okdata.online/zh/apis/spotify/artists/get/) | `spotify.artists.get` | Account | $0.0035/次 |
| [Spotify 歌手专辑](https://okdata.online/zh/apis/spotify/artists/albums/list/) | `spotify.list.artist_albums` | Music[] | $0.0035/次 · 每页约 50 条结果 |
| [Spotify 播客节目](https://okdata.online/zh/apis/spotify/shows/get/) | `spotify.get.show` | Account | $0.0025/次 |
| [Spotify 播客单集](https://okdata.online/zh/apis/spotify/shows/episodes/list/) | `spotify.list.show_episodes` | Post[] | $0.0025/次 · 每页约 50 条帖子 |
| [Spotify 专辑](https://okdata.online/zh/apis/spotify/albums/get/) | `spotify.get.album` | Music | $0.0035/次 |

## 适合做什么

- 热点研究: `spotify.tracks.search`
- 内容调研: `spotify.tracks.search`, `spotify.tracks.get`, `spotify.get.track_lyrics`, `spotify.list.artist_albums`, `spotify.list.show_episodes`, `spotify.get.album`
- 竞品监控: `spotify.tracks.get`, `spotify.artists.get`, `spotify.list.artist_albums`, `spotify.get.show`, `spotify.list.show_episodes`
- 找博主: `spotify.artists.get`, `spotify.get.show`
