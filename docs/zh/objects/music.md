# Music

> 短视频使用的一段音乐或原声：标题、作者、时长、封面、音频地址和使用它的作品数。

网页版：https://okdata.online/zh/docs/objects/music/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 音乐 ID，douyin.music.get 直接用它。 |
| `url` | string \| null | 平台上的音乐页面。 |
| `title` | string | 标题，平台原文。 |
| `artist` | string \| null | 署名：歌手，或原声出自的账号。 |
| `album` | string \| null | 专辑（有的话）。 |
| `duration_seconds` | integer \| null | 时长（秒）。 |
| `cover_url` | string \| null | 封面图，链接几小时后失效。 |
| `audio_url` | string \| null | 音频文件地址，几小时后失效，请尽快下载。 |
| `uses` | integer \| null | 使用它的作品数，平台统计。 |
| `original` | boolean \| null | true：用户自己视频里的原声；false：正版曲库里的音乐。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 Music 的接口

- [网易云音乐榜单](https://okdata.online/zh/apis/netease_music/charts/list/) (`netease_music.charts.list`): $0.0025/次 · 每页约 20 条结果
- [抖音音乐搜索](https://okdata.online/zh/apis/douyin/music/search/) (`douyin.search.music`): $0.022/次 · 每页约 10 条结果
- [抖音音乐详情](https://okdata.online/zh/apis/douyin/music/get/) (`douyin.get.music`): $0.0025/次
- [抖音音乐榜](https://okdata.online/zh/apis/douyin/music/trending/) (`douyin.music.trending`): $0.0025/次 · 每页约 50 条结果
- [快手音乐榜](https://okdata.online/zh/apis/kuaishou/music/trending/) (`kuaishou.music.trending`): $0.0025/次 · 每页约 25 条结果
- [SoundCloud 音轨搜索](https://okdata.online/zh/apis/soundcloud/tracks/search/) (`soundcloud.tracks.search`): $0.0035/次 · 每页约 20 条结果
- [SoundCloud 音轨详情](https://okdata.online/zh/apis/soundcloud/tracks/get/) (`soundcloud.tracks.get`): $0.0035/次
- [Spotify 歌曲搜索](https://okdata.online/zh/apis/spotify/tracks/search/) (`spotify.tracks.search`): $0.0035/次 · 每页约 20 条结果
- [Spotify 歌曲详情](https://okdata.online/zh/apis/spotify/tracks/get/) (`spotify.tracks.get`): $0.0035/次
- [Spotify 歌手专辑](https://okdata.online/zh/apis/spotify/artists/albums/list/) (`spotify.list.artist_albums`): $0.0035/次 · 每页约 50 条结果
- [TikTok 音乐榜](https://okdata.online/zh/apis/tiktok/trends/music/list/) (`tiktok.trends.music.list`): $0.0025/次 · 每页约 10 条结果
- [TikTok 音乐搜索](https://okdata.online/zh/apis/tiktok/music/search/) (`tiktok.music.search`): $0.0025/次 · 每页约 30 条结果
- [TikTok 音乐详情](https://okdata.online/zh/apis/tiktok/music/get/) (`tiktok.get.music`): $0.0025/次
- [Instagram 音乐搜索](https://okdata.online/zh/apis/instagram/music/search/) (`instagram.search.music`): $0.005/次 · 每页约 10 条结果
- [Spotify 专辑](https://okdata.online/zh/apis/spotify/albums/get/) (`spotify.get.album`): $0.0035/次
- [SoundCloud 播放列表搜索](https://okdata.online/zh/apis/soundcloud/playlists/search/) (`soundcloud.search.playlists`): $0.0035/次 · 每页约 20 条结果
- [快手音乐搜索](https://okdata.online/zh/apis/kuaishou/music/search/) (`kuaishou.search.music`): $0.022/次 · 每页约 48 条结果
- [YouTube Music 新发行](https://okdata.online/zh/apis/youtube/music/releases/list/) (`youtube.list.music_releases`): $0.06/次 · 每页约 50 条结果
- [网易云音乐歌曲详情](https://okdata.online/zh/apis/netease_music/songs/get/) (`netease_music.get.song`): $0.035/次
- [网易云音乐榜单目录](https://okdata.online/zh/apis/netease_music/charts/directory/list/) (`netease_music.list.chart_directory`): $0.06/次 · 每页约 70 条结果
- [网易云音乐新歌速递](https://okdata.online/zh/apis/netease_music/songs/new/list/) (`netease_music.list.new_songs`): $0.028/次 · 每页约 100 条结果
