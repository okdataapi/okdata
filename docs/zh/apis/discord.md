# Discord API

> Discord 公开服务器：按邀请码取服务器资料（成员数、在线数、助力和功能）和公开挂件。

网页版：https://okdata.online/zh/apis/discord/

3 个接口，每次 $0.0025 到 $0.007。地区：海外。不需要Discord账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Discord 服务器资料](https://okdata.online/zh/apis/discord/servers/get/) | `discord.get.server` | Community | $0.0025/次 |
| [Discord 服务器公开挂件](https://okdata.online/zh/apis/discord/servers/widget/get/) | `discord.get.server_widget` | Community | $0.007/次 |
| [Discord 公开服务器目录](https://okdata.online/zh/apis/discord/servers/directory/list/) | `discord.list.directory_servers` | Community[] | $0.0035/次 · 每页约 20 条结果 |

## 适合做什么

- 竞品监控: `discord.get.server`, `discord.get.server_widget`
- 找博主: `discord.list.directory_servers`
- 热点研究: `discord.list.directory_servers`
