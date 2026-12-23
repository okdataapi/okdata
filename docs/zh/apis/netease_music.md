# 网易云音乐 API

> 国内音乐平台：飙升榜，带歌名、歌手和专辑。

网页版：https://okdata.online/zh/apis/netease_music/

2 个接口，每次 $0.0025。地区：中国大陆。不需要网易云音乐账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [网易云音乐榜单](https://okdata.online/zh/apis/netease_music/charts/list/) | `netease_music.charts.list` | Music[] | $0.0025/次 · 每页约 20 条结果 |
| [网易云音乐随机热评](https://okdata.online/zh/apis/netease_music/hot_comments/random/) | `netease_music.get.random_hot_comment` | Snippet | $0.0025/次 |

## 适合做什么

- 热点研究: `netease_music.charts.list`
- 内容调研: `netease_music.get.random_hot_comment`
