# Music

> A sound or song short videos use: title, artist, length, cover, audio link and how many posts use it.

Canonical page: https://okdata.online/docs/objects/music/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | The music ID; douyin.music.get takes it. |
| `url` | string \| null | The music's page on the platform. |
| `title` | string | Title, as the platform shows it. |
| `artist` | string \| null | Who it is credited to: the singer, or the account an original sound comes from. |
| `album` | string \| null | Album, where given. |
| `duration_seconds` | integer \| null | Length in seconds. |
| `cover_url` | string \| null | Cover image; the link expires in hours. |
| `audio_url` | string \| null | The audio file; the link expires in hours, so download it soon. |
| `uses` | integer \| null | Posts made with it, as the platform counts them. |
| `original` | boolean \| null | true: an original sound from a user's own video; false: a licensed track. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a Music

- [NetEase Cloud Music charts](https://okdata.online/apis/netease_music/charts/list/) (`netease_music.charts.list`): $0.0025 per call · about 20 results per page
- [Douyin music search](https://okdata.online/apis/douyin/music/search/) (`douyin.search.music`): $0.022 per call · about 10 results per page
- [Douyin music detail](https://okdata.online/apis/douyin/music/get/) (`douyin.get.music`): $0.0025 per call
- [Douyin music chart](https://okdata.online/apis/douyin/music/trending/) (`douyin.music.trending`): $0.0025 per call · about 50 results per page
- [Kuaishou music chart](https://okdata.online/apis/kuaishou/music/trending/) (`kuaishou.music.trending`): $0.0025 per call · about 25 results per page
- [SoundCloud track search](https://okdata.online/apis/soundcloud/tracks/search/) (`soundcloud.tracks.search`): $0.0035 per call · about 20 results per page
- [SoundCloud track details](https://okdata.online/apis/soundcloud/tracks/get/) (`soundcloud.tracks.get`): $0.0035 per call
- [Spotify track search](https://okdata.online/apis/spotify/tracks/search/) (`spotify.tracks.search`): $0.0035 per call · about 20 results per page
- [Spotify track details](https://okdata.online/apis/spotify/tracks/get/) (`spotify.tracks.get`): $0.0035 per call
- [Spotify artist albums](https://okdata.online/apis/spotify/artists/albums/list/) (`spotify.list.artist_albums`): $0.0035 per call · about 50 results per page
- [TikTok music chart](https://okdata.online/apis/tiktok/trends/music/list/) (`tiktok.trends.music.list`): $0.0025 per call · about 10 results per page
- [TikTok music search](https://okdata.online/apis/tiktok/music/search/) (`tiktok.music.search`): $0.0025 per call · about 30 results per page
- [TikTok music detail](https://okdata.online/apis/tiktok/music/get/) (`tiktok.get.music`): $0.0025 per call
- [Instagram music search](https://okdata.online/apis/instagram/music/search/) (`instagram.search.music`): $0.005 per call · about 10 results per page
- [Spotify album](https://okdata.online/apis/spotify/albums/get/) (`spotify.get.album`): $0.0035 per call
- [SoundCloud playlist search](https://okdata.online/apis/soundcloud/playlists/search/) (`soundcloud.search.playlists`): $0.0035 per call · about 20 results per page
- [Kuaishou music search](https://okdata.online/apis/kuaishou/music/search/) (`kuaishou.search.music`): $0.022 per call · about 48 results per page
- [YouTube Music new releases](https://okdata.online/apis/youtube/music/releases/list/) (`youtube.list.music_releases`): $0.06 per call · about 50 results per page
- [NetEase Cloud Music song](https://okdata.online/apis/netease_music/songs/get/) (`netease_music.get.song`): $0.035 per call
- [NetEase Cloud Music chart directory](https://okdata.online/apis/netease_music/charts/directory/list/) (`netease_music.list.chart_directory`): $0.06 per call · about 70 results per page
- [NetEase Cloud Music new songs](https://okdata.online/apis/netease_music/songs/new/list/) (`netease_music.list.new_songs`): $0.028 per call · about 100 results per page
