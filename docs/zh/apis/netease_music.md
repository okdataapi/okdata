# 网易云音乐 API

> 国内音乐平台：任意官方榜单里的歌和榜单目录、新歌速递、歌曲详情（含歌词）和音乐百科、热门歌手和歌手榜。

网页版：https://okdata.online/zh/apis/netease_music/

8 个接口，每次 $0.0025 到 $0.06。地区：中国大陆。不需要网易云音乐账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [网易云音乐榜单](https://okdata.online/zh/apis/netease_music/charts/list/) | `netease_music.charts.list` | Music[] | $0.0025/次 · 每页约 20 条结果 |
| [网易云音乐随机热评](https://okdata.online/zh/apis/netease_music/hot_comments/random/) | `netease_music.get.random_hot_comment` | Snippet | $0.0025/次 |
| [网易云音乐歌曲详情](https://okdata.online/zh/apis/netease_music/songs/get/) | `netease_music.get.song` | Music | $0.035/次 |
| [网易云音乐歌曲百科](https://okdata.online/zh/apis/netease_music/songs/facts/list/) | `netease_music.list.song_facts` | Snippet[] | $0.035/次 · 每页约 12 条结果 |
| [网易云音乐榜单目录](https://okdata.online/zh/apis/netease_music/charts/directory/list/) | `netease_music.list.chart_directory` | Music[] | $0.06/次 · 每页约 70 条结果 |
| [网易云音乐新歌速递](https://okdata.online/zh/apis/netease_music/songs/new/list/) | `netease_music.list.new_songs` | Music[] | $0.028/次 · 每页约 100 条结果 |
| [网易云音乐热门歌手](https://okdata.online/zh/apis/netease_music/artists/trending/) | `netease_music.trending.artists` | Account[] | $0.06/次 · 每页约 20 个账号 |
| [网易云音乐歌手榜](https://okdata.online/zh/apis/netease_music/artists/chart/list/) | `netease_music.list.artist_chart` | Account[] | $0.06/次 · 每页约 100 个账号 |

## 适合做什么

- 热点研究: `netease_music.charts.list`, `netease_music.list.song_facts`, `netease_music.list.chart_directory`, `netease_music.list.new_songs`, `netease_music.trending.artists`, `netease_music.list.artist_chart`
- 内容调研: `netease_music.get.random_hot_comment`, `netease_music.get.song`, `netease_music.list.song_facts`, `netease_music.list.new_songs`
- 找博主: `netease_music.trending.artists`, `netease_music.list.artist_chart`
