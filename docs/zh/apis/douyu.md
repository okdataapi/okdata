# 斗鱼 API

> 国内游戏直播平台：直播分区、某个分区正在直播的房间（带斗鱼热度），以及单个直播间：是否在播、标题、分区、开播时间和主播。

网页版：https://okdata.online/zh/apis/douyu/

3 个接口，每次 $0.0025 到 $0.19。地区：中国大陆。不需要斗鱼账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [斗鱼直播分区](https://okdata.online/zh/apis/douyu/categories/list/) | `douyu.list.categories` | SearchFilter[] | $0.007/次 · 每页约 100 条结果 |
| [斗鱼分区直播间](https://okdata.online/zh/apis/douyu/categories/rooms/list/) | `douyu.list.category_rooms` | LiveRoom[] | $0.19/次 · 每页约 100 条结果 |
| [斗鱼直播间](https://okdata.online/zh/apis/douyu/live/rooms/get/) | `douyu.get.live_room` | LiveRoom | $0.0025/次 |

## 适合做什么

- 热点研究: `douyu.list.categories`, `douyu.list.category_rooms`
- 找博主: `douyu.list.category_rooms`, `douyu.get.live_room`
- 竞品监控: `douyu.get.live_room`
