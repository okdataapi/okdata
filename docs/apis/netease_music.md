# NetEase Cloud Music API

> China's music streaming app: the rising chart, with song, artists and album.

Canonical page: https://okdata.online/apis/netease_music/

2 endpoints, $0.0025 per call. Region: Mainland China. No NetEase Cloud Music login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [NetEase Cloud Music charts](https://okdata.online/apis/netease_music/charts/list/) | `netease_music.charts.list` | Music[] | $0.0025 per call · about 20 results per page |
| [Random NetEase Cloud Music hot comment](https://okdata.online/apis/netease_music/hot_comments/random/) | `netease_music.get.random_hot_comment` | Snippet | $0.0025 per call |

## Good for

- Trend research: `netease_music.charts.list`
- Content research: `netease_music.get.random_hot_comment`
