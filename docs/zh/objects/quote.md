# Quote

> 一只股票、基金、指数、代币或期权合约的最新行情：价格、涨跌、成交量和市值。

网页版：https://okdata.online/zh/docs/objects/quote/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string \| null | 传给该平台其他接口的值：Yahoo Finance 上是股票代码；代币是它的 id（bitcoin、usd-coin，有的话）。 |
| `rank` | integer \| null | 在榜单或列表里的位置，从 1 开始；按代码查询时为 null。 |
| `symbol` | string | 股票代码、合约代码或代币符号。 |
| `name` | string \| null | 名称：公司、基金或代币；期权合约是标的、到期日、行权价和看涨或看跌。 |
| `type` | string \| null | 类型：equity（股票）、etf、mutualfund（共同基金）、index（指数）、cryptocurrency（加密货币）等；期权合约为 call 或 put。 |
| `exchange` | string \| null | 交易所，用平台的叫法。 |
| `currency` | string \| null | 价格的货币，ISO 4217 代码。 |
| `price` | number \| null | 最新价，单位见 currency。 |
| `change` | number \| null | 较前一收盘价的涨跌额，单位见 currency。 |
| `change_pct` | number \| null | 同一涨跌的百分比（1.5 即 1.5%）。 |
| `bid` | number \| null | 买一价（有的话）。 |
| `ask` | number \| null | 卖一价（有的话）。 |
| `volume` | number \| null | 当日成交量：股数或合约数；代币为最近 24 小时成交额，单位见 currency。 |
| `market_cap` | number \| null | 市值，单位见 currency。 |
| `at` | string \| null | 价格的时间，ISO 8601，UTC（有的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 Quote 的接口

- [Yahoo Finance 行情](https://okdata.online/zh/apis/yahoo_finance/quotes/get/) (`yahoo_finance.get.quote`): $0.0035/次
- [Yahoo Finance 期权链](https://okdata.online/zh/apis/yahoo_finance/options/list/) (`yahoo_finance.list.option_chain`): $0.0035/次 · 每页约 80 条结果
- [Yahoo Finance 榜单](https://okdata.online/zh/apis/yahoo_finance/tickers/trending/) (`yahoo_finance.trending.tickers`): $0.0035/次 · 每页约 10 条结果
- [代币价格](https://okdata.online/zh/apis/crypto/quotes/get/) (`crypto.get.quote`): $0.0035/次
- [代币排行榜](https://okdata.online/zh/apis/crypto/tokens/trending/) (`crypto.trending.tokens`): $0.022/次 · 每页约 20 条结果
- [Polymarket 买卖盘](https://okdata.online/zh/apis/polymarket/markets/order_book/get/) (`polymarket.get.order_book`): $0.005/次
- [上海黄金交易所金银价格](https://okdata.online/zh/apis/all/gold/prices/) (`all.list.gold_prices`): $0.0025/次 · 每页约 11 条结果
- [国际原油价格（WTI 或布伦特）](https://okdata.online/zh/apis/all/crude_oil/get/) (`all.get.crude_oil_price`): $0.0025/次
- [银行外汇牌价](https://okdata.online/zh/apis/all/exchange_rates/list/) (`all.list.bank_exchange_rates`): $0.0025/次 · 每页约 50 条结果
