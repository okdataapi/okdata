# Yahoo Finance 雅虎财经 API

> 按代码取行情数据：报价、从分钟到数十年的历史价格、新闻、财务报表、分析师评级和期权链，以及涨跌幅、成交活跃和基金等榜单。

网页版：https://okdata.online/zh/apis/yahoo_finance/

7 个接口，每次 $0.0035。地区：海外。不需要Yahoo Finance 雅虎财经账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Yahoo Finance 行情](https://okdata.online/zh/apis/yahoo_finance/quotes/get/) | `yahoo_finance.get.quote` | Quote | $0.0035/次 |
| [Yahoo Finance 历史行情](https://okdata.online/zh/apis/yahoo_finance/prices/history/) | `yahoo_finance.history.prices` | PricePoint[] | $0.0035/次 · 每页约 21 条结果 |
| [Yahoo Finance 个股新闻](https://okdata.online/zh/apis/yahoo_finance/news/list/) | `yahoo_finance.list.news` | NewsArticle[] | $0.0035/次 · 每页约 10 条结果 |
| [Yahoo Finance 财务报表](https://okdata.online/zh/apis/yahoo_finance/financials/list/) | `yahoo_finance.list.financial_statements` | FinancialReport[] | $0.0035/次 · 每页约 16 条结果 |
| [Yahoo Finance 分析师评级](https://okdata.online/zh/apis/yahoo_finance/analyst_ratings/list/) | `yahoo_finance.list.analyst_ratings` | FinancialReport[] | $0.0035/次 · 每页约 100 条结果 |
| [Yahoo Finance 期权链](https://okdata.online/zh/apis/yahoo_finance/options/list/) | `yahoo_finance.list.option_chain` | Quote[] | $0.0035/次 · 每页约 80 条结果 |
| [Yahoo Finance 榜单](https://okdata.online/zh/apis/yahoo_finance/tickers/trending/) | `yahoo_finance.trending.tickers` | Quote[] | $0.0035/次 · 每页约 10 条结果 |

## 适合做什么

- 竞品监控: `yahoo_finance.get.quote`, `yahoo_finance.list.news`, `yahoo_finance.list.financial_statements`, `yahoo_finance.list.analyst_ratings`
- 热点研究: `yahoo_finance.get.quote`, `yahoo_finance.history.prices`, `yahoo_finance.list.analyst_ratings`, `yahoo_finance.list.option_chain`, `yahoo_finance.trending.tickers`
- 内容调研: `yahoo_finance.list.news`
