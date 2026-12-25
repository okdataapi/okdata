# NetEase Cloud Music API

> China's music streaming app: the songs of any official chart and the chart directory, new songs, a song's details with lyrics and its facts card, the popular artists and the artist charts.

Canonical page: https://okdata.online/apis/netease_music/

8 endpoints, $0.0025 to $0.06 per call. Region: Mainland China. No NetEase Cloud Music login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [NetEase Cloud Music charts](https://okdata.online/apis/netease_music/charts/list/) | `netease_music.charts.list` | Music[] | $0.0025 per call · about 20 results per page |
| [Random NetEase Cloud Music hot comment](https://okdata.online/apis/netease_music/hot_comments/random/) | `netease_music.get.random_hot_comment` | Snippet | $0.0025 per call |
| [NetEase Cloud Music song](https://okdata.online/apis/netease_music/songs/get/) | `netease_music.get.song` | Music | $0.035 per call |
| [NetEase Cloud Music song facts](https://okdata.online/apis/netease_music/songs/facts/list/) | `netease_music.list.song_facts` | Snippet[] | $0.035 per call · about 12 results per page |
| [NetEase Cloud Music chart directory](https://okdata.online/apis/netease_music/charts/directory/list/) | `netease_music.list.chart_directory` | Music[] | $0.06 per call · about 70 results per page |
| [NetEase Cloud Music new songs](https://okdata.online/apis/netease_music/songs/new/list/) | `netease_music.list.new_songs` | Music[] | $0.028 per call · about 100 results per page |
| [NetEase Cloud Music popular artists](https://okdata.online/apis/netease_music/artists/trending/) | `netease_music.trending.artists` | Account[] | $0.06 per call · about 20 accounts per page |
| [NetEase Cloud Music artist chart](https://okdata.online/apis/netease_music/artists/chart/list/) | `netease_music.list.artist_chart` | Account[] | $0.06 per call · about 100 accounts per page |

## Good for

- Trend research: `netease_music.charts.list`, `netease_music.list.song_facts`, `netease_music.list.chart_directory`, `netease_music.list.new_songs`, `netease_music.trending.artists`, `netease_music.list.artist_chart`
- Content research: `netease_music.get.random_hot_comment`, `netease_music.get.song`, `netease_music.list.song_facts`, `netease_music.list.new_songs`
- Creator discovery: `netease_music.trending.artists`, `netease_music.list.artist_chart`
