# PriceQuote

> 平台给出的一个价格及其走势：某个机型的二手成交价或在售价、回收最高价，或黄金每克的回收价。

网页版：https://okdata.online/zh/docs/objects/price_quote/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 所报价的对象：机型 ID（可传给机型相关接口），或 gold（黄金）。 |
| `name` | string | 平台显示的名称。 |
| `type` | string | deal 为成交价，listing 为在售价，trade_in 为平台回收价。 |
| `currency` | string \| null | ISO 4217 货币代码。 |
| `unit` | string | 价格的计价单位：item 为每件，gram 为每克（黄金）。 |
| `price` | number \| null | 最新价格：序列里最近的一个点，或报价本身；机型回收为最高回收价，回收参考价和回收行情里为参考价（最近 4 周回收成交的加权均价）。 |
| `price_min` | number \| null | 序列覆盖期间的最低价（有给出时）。 |
| `price_max` | number \| null | 序列覆盖期间的最高价（有给出时）。 |
| `quoted_at` | string \| null | 报价时间（ISO 8601，UTC，有给出时）。 |
| `history` | QuotePoint[] | 价格走势，从早到晚：机型按周，黄金和回收行情按天；没有时为空数组。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### QuotePoint

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | string | 日期，YYYY-MM-DD；按周的序列是那一周的第一天。 |
| `price` | number \| null | 当天的价格，按周的序列是那一周的均价，单位见所在行情的 currency。 |
| `price_min` | number \| null | 那一周的最低价；按天的序列为 null。 |
| `price_max` | number \| null | 那一周的最高价；按天的序列为 null。 |

## 返回 PriceQuote 的接口

- [转转回收机型搜索](https://okdata.online/zh/apis/zhuanzhuan/models/search/) (`zhuanzhuan.search.models`): $0.06/次 · 每页约 50 条结果
- [转转机型二手行情](https://okdata.online/zh/apis/zhuanzhuan/models/prices/history/) (`zhuanzhuan.history.model_prices`): $0.035/次 · 每页约 2 条结果
- [转转黄金回收价](https://okdata.online/zh/apis/zhuanzhuan/gold/price/get/) (`zhuanzhuan.get.gold_price`): $0.035/次
- [转转回收行情](https://okdata.online/zh/apis/zhuanzhuan/trade_in/market/list/) (`zhuanzhuan.list.trade_in_market`): $0.06/次 · 每页约 20 条结果
- [转转回收价目表](https://okdata.online/zh/apis/zhuanzhuan/trade_in/prices/list/) (`zhuanzhuan.list.trade_in_prices`): $0.06/次 · 每页约 4000 条结果
- [转转机型回收参考价](https://okdata.online/zh/apis/zhuanzhuan/trade_in/quote/get/) (`zhuanzhuan.get.trade_in_quote`): $0.035/次
- [转转回收热门机型榜](https://okdata.online/zh/apis/zhuanzhuan/trade_in/models/trending/) (`zhuanzhuan.trending.trade_in_models`): $0.06/次 · 每页约 10 条结果
- [转转热销机型榜](https://okdata.online/zh/apis/zhuanzhuan/bestsellers/list/) (`zhuanzhuan.list.bestsellers`): $0.06/次 · 每页约 20 条结果
- [Trendyol 每日价格走势](https://okdata.online/zh/apis/trendyol/products/prices/history/) (`trendyol.history.product_prices`): $0.035/次
