# PredictionMarket

> 预测市场上的一个问题，或把几个问题归在一起的事件：各结果及其价格（市场给出的概率）、成交额、流动性和时间。

网页版：https://okdata.online/zh/docs/objects/prediction_market/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | slug；市场的 slug 可传给 polymarket.list.trades。 |
| `url` | string \| null | 页面地址。 |
| `title` | string | 问题，或事件的名称。 |
| `description` | string \| null | 平台给出的结算规则说明。 |
| `status` | string \| null | open（交易中）或 closed（已结束）。 |
| `outcomes` | Outcome[] | 各结果及其价格；事件列出其下市场的结果，最多 10 个市场。 |
| `winning_outcome` | string \| null | 结束后结算的结果。 |
| `market_count` | integer \| null | 事件下的市场数；市场本身为 null。 |
| `volume` | number \| null | 累计成交额，美元。 |
| `volume_24h` | number \| null | 最近 24 小时成交额，美元。 |
| `liquidity` | number \| null | 订单簿上的流动性，美元。 |
| `open_interest` | number \| null | 未平仓份额的价值，美元（有的话）。 |
| `tags` | string[] | 平台的标签。 |
| `event_id` | string \| null | 市场所属的事件（slug）。 |
| `image_url` | string \| null | 配图。 |
| `start_at` | string \| null | 开始交易时间，ISO 8601，UTC。 |
| `end_at` | string \| null | 预定结束时间，ISO 8601，UTC。 |
| `closed_at` | string \| null | 实际结束时间，ISO 8601，UTC。 |
| `created_at` | string \| null | 创建时间，ISO 8601，UTC。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### Outcome

| 字段 | 类型 | 说明 |
|---|---|---|
| `label` | string | 结果：Yes、No、某支球队、某位候选人等。 |
| `price` | number \| null | 0 到 1：市场给出的这个结果的概率。 |
| `market_id` | string \| null | 在事件里时为该结果所属的市场（slug）；在市场本身里为 null。 |
| `market_title` | string \| null | 在事件里时为那个市场的问题。 |

## 返回 PredictionMarket 的接口

- [Polymarket 事件](https://okdata.online/zh/apis/polymarket/events/list/) (`polymarket.list.events`): $0.016/次 · 每页约 20 条结果
- [Polymarket 市场](https://okdata.online/zh/apis/polymarket/markets/list/) (`polymarket.list.markets`): $0.016/次 · 每页约 20 条结果
- [Polymarket 单个市场](https://okdata.online/zh/apis/polymarket/markets/get/) (`polymarket.get.market`): $0.0025/次
- [Polymarket 单个事件](https://okdata.online/zh/apis/polymarket/events/get/) (`polymarket.get.event`): $0.0025/次
