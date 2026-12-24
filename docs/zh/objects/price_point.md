# PricePoint

> 价格序列里的一个点：K 线上的一根（开盘、最高、最低、收盘和成交量）、某一时刻的价格，或一笔成交。

网页版：https://okdata.online/zh/docs/objects/price_point/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `symbol` | string | 标的：股票代码或代币符号，预测市场成交所在的市场（slug），或二手交易的机型（机型 ID；页面不给 ID 时为机型名称）。 |
| `name` | string \| null | 预测市场成交时为所买卖的结果；二手交易为这台的成色等级和配置。 |
| `at` | string | K 线的开始时间、价格对应的时刻，或成交时间，ISO 8601，UTC。 |
| `price` | number \| null | K 线的收盘价、该时刻的价格，或成交价。 |
| `open` | number \| null | K 线的开盘价。 |
| `high` | number \| null | K 线的最高价。 |
| `low` | number \| null | K 线的最低价。 |
| `volume` | number \| null | K 线内的成交量，或这笔成交的数量。 |
| `side` | string \| null | 成交方向：buy（买）或 sell（卖）。 |
| `currency` | string \| null | 价格的货币，ISO 4217 代码（已知时）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 PricePoint 的接口

- [Yahoo Finance 历史行情](https://okdata.online/zh/apis/yahoo_finance/prices/history/) (`yahoo_finance.history.prices`): $0.0035/次 · 每页约 21 条结果
- [代币历史价格](https://okdata.online/zh/apis/crypto/prices/history/) (`crypto.history.prices`): $0.0035/次 · 每页约 30 条结果
- [Polymarket 市场成交](https://okdata.online/zh/apis/polymarket/markets/trades/list/) (`polymarket.list.trades`): $0.016/次 · 每页约 50 条结果
- [Kalshi 市场价格走势](https://okdata.online/zh/apis/kalshi/prices/history/) (`kalshi.history.prices`): $0.016/次 · 每页约 168 条结果
- [转转机型成交记录](https://okdata.online/zh/apis/zhuanzhuan/models/deals/list/) (`zhuanzhuan.list.model_deals`): $0.06/次 · 每页约 40 条结果
- [转转回收成交记录](https://okdata.online/zh/apis/zhuanzhuan/trade_in/deals/list/) (`zhuanzhuan.list.trade_in_deals`): $0.06/次 · 每页约 10 条结果
