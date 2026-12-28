# Polymarket API

> 预测市场：事件和市场及每个结果的价格（市场给出的概率）、成交额和流动性、某个市场的最新成交、事件所属的系列，以及有市场的全部体育项目和联赛。不提供交易者信息。

网页版：https://okdata.online/zh/apis/polymarket/

9 个接口，每次 $0.0025 到 $0.016。地区：海外。不需要Polymarket账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Polymarket 事件](https://okdata.online/zh/apis/polymarket/events/list/) | `polymarket.list.events` | PredictionMarket[] | $0.016/次 · 每页约 20 条结果 |
| [Polymarket 市场](https://okdata.online/zh/apis/polymarket/markets/list/) | `polymarket.list.markets` | PredictionMarket[] | $0.016/次 · 每页约 20 条结果 |
| [Polymarket 市场成交](https://okdata.online/zh/apis/polymarket/markets/trades/list/) | `polymarket.list.trades` | PricePoint[] | $0.016/次 · 每页约 50 条结果 |
| [Polymarket 单个市场](https://okdata.online/zh/apis/polymarket/markets/get/) | `polymarket.get.market` | PredictionMarket | $0.0025/次 |
| [Polymarket 买卖盘](https://okdata.online/zh/apis/polymarket/markets/order_book/get/) | `polymarket.get.order_book` | Quote | $0.005/次 |
| [Polymarket 单个事件](https://okdata.online/zh/apis/polymarket/events/get/) | `polymarket.get.event` | PredictionMarket | $0.0025/次 |
| [Polymarket 标签](https://okdata.online/zh/apis/polymarket/tags/list/) | `polymarket.list.tags` | Topic[] | $0.007/次 · 每页约 50 条结果 |
| [Polymarket 体育项目和联赛](https://okdata.online/zh/apis/polymarket/sports/list/) | `polymarket.list.sports` | Topic[] | $0.007/次 · 每页约 500 条结果 |
| [Polymarket 系列](https://okdata.online/zh/apis/polymarket/series/list/) | `polymarket.list.series` | Topic[] | $0.016/次 · 每页约 20 条结果 |

## 适合做什么

- 热点研究: `polymarket.list.events`, `polymarket.list.markets`, `polymarket.list.trades`, `polymarket.get.market`, `polymarket.get.order_book`, `polymarket.get.event`, `polymarket.list.tags`, `polymarket.list.sports`, `polymarket.list.series`
