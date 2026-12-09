# Pinterest API

> 大家收藏灵感图片的平台：Pin 搜索、带收藏数和外链的 Pin 详情，以及画板里的 Pin。

网页版：https://okdata.online/zh/apis/pinterest/

3 个接口，每次 $0.004。地区：海外。不需要Pinterest账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Pinterest Pin 搜索](https://okdata.online/zh/apis/pinterest/pins/search/) | `pinterest.pins.search` | Post[] | $0.004/次 · 每页约 20 条帖子 |
| [Pinterest Pin 详情](https://okdata.online/zh/apis/pinterest/pins/get/) | `pinterest.pins.get` | Post | $0.004/次 |
| [Pinterest 画板 Pin](https://okdata.online/zh/apis/pinterest/boards/pins/list/) | `pinterest.boards.pins.list` | Post[] | $0.004/次 · 每页约 16 条帖子 |

## 适合做什么

- 内容调研: `pinterest.pins.search`, `pinterest.pins.get`, `pinterest.boards.pins.list`
- 热点研究: `pinterest.pins.search`
- 选品定价: `pinterest.pins.search`
- 竞品监控: `pinterest.pins.get`, `pinterest.boards.pins.list`
