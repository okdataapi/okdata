# Kalshi API

> 美国受监管的预测市场：某个市场按分钟、小时或天的价格走势，带 Yes 买卖价、成交量和未平仓量。不提供交易者信息。

网页版：https://okdata.online/zh/apis/kalshi/

1 个接口，每次 $0.016。地区：海外。不需要Kalshi账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Kalshi 市场价格走势](https://okdata.online/zh/apis/kalshi/prices/history/) | `kalshi.history.prices` | PricePoint[] | $0.016/次 · 每页约 168 条结果 |

## 适合做什么

- 热点研究: `kalshi.history.prices`
