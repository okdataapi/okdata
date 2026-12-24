# 加密货币 API

> 加密货币：代币的现价和近期价格走势，按市值、24 小时成交额或涨跌排的前 20 名代币（可看全部或 AI、DeFi、公链、二层网络、Meme 等分类），代币今天和每天的流通量、上线的交易所，以及 13 家加密媒体的新闻。

网页版：https://okdata.online/zh/apis/crypto/

7 个接口，每次 $0.0035 到 $0.022。地区：海外。不需要加密货币账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [代币价格](https://okdata.online/zh/apis/crypto/quotes/get/) | `crypto.get.quote` | Quote | $0.0035/次 |
| [代币历史价格](https://okdata.online/zh/apis/crypto/prices/history/) | `crypto.history.prices` | PricePoint[] | $0.0035/次 · 每页约 30 条结果 |
| [代币排行榜](https://okdata.online/zh/apis/crypto/tokens/trending/) | `crypto.trending.tokens` | Quote[] | $0.022/次 · 每页约 20 条结果 |
| [代币供应量](https://okdata.online/zh/apis/crypto/supply/get/) | `crypto.get.supply` | FinancialReport | $0.022/次 |
| [代币上线交易所](https://okdata.online/zh/apis/crypto/listings/get/) | `crypto.get.listings` | FinancialReport | $0.022/次 |
| [加密货币新闻](https://okdata.online/zh/apis/crypto/news/list/) | `crypto.list.news` | NewsArticle[] | $0.012/次 · 每页约 20 条结果 |
| [代币流通量历史](https://okdata.online/zh/apis/crypto/supply/history/) | `crypto.history.supply` | FinancialReport[] | $0.022/次 · 每页约 90 条结果 |

## 适合做什么

- 热点研究: `crypto.get.quote`, `crypto.history.prices`, `crypto.trending.tokens`, `crypto.get.supply`, `crypto.get.listings`, `crypto.list.news`, `crypto.history.supply`
- 竞品监控: `crypto.get.listings`
- 内容调研: `crypto.list.news`
