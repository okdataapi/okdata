# Roblox 罗布乐思 API

> 玩家自己做游戏、玩别人做的游戏的游戏平台：按关键词搜游戏（含此刻在线人数和总访问量），单个游戏的收藏、点赞点踩、单服人数和简介，以及虚拟形象商店的道具（Robux 价格、转售价和收藏数）。

网页版：https://okdata.online/zh/apis/roblox/

3 个接口，每次 $0.0025 到 $0.022。地区：海外。不需要Roblox 罗布乐思账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Roblox 游戏搜索](https://okdata.online/zh/apis/roblox/games/search/) | `roblox.search.games` | Product[] | $0.022/次 · 每页约 20 个商品 |
| [Roblox 游戏详情](https://okdata.online/zh/apis/roblox/games/get/) | `roblox.get.game` | Product | $0.0025/次 |
| [Roblox 虚拟形象商店道具](https://okdata.online/zh/apis/roblox/avatar_items/list/) | `roblox.list.avatar_items` | Product[] | $0.016/次 · 每页约 20 个商品 |

## 适合做什么

- 选品定价: `roblox.search.games`, `roblox.get.game`, `roblox.list.avatar_items`
- 热点研究: `roblox.search.games`, `roblox.list.avatar_items`
- 竞品监控: `roblox.get.game`
