# Steam API

> Valve 的 PC 游戏商店：游戏商店页（价格、折扣、评测数和在线人数）和游戏公告资讯。

网页版：https://okdata.online/zh/apis/steam/

2 个接口，每次 $0.0025 到 $0.06。地区：海外。不需要Steam账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Steam 游戏详情](https://okdata.online/zh/apis/steam/games/get/) | `steam.get.game` | Product | $0.0025/次 |
| [Steam 游戏公告和资讯](https://okdata.online/zh/apis/steam/games/news/list/) | `steam.list.game_news` | Post[] | $0.06/次 · 每页约 20 条帖子 |

## 适合做什么

- 选品定价: `steam.get.game`
- 竞品监控: `steam.get.game`, `steam.list.game_news`
- 内容调研: `steam.list.game_news`
