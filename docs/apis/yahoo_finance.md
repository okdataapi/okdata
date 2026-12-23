# Yahoo Finance API

> Market data by ticker: a quote, price history from minutes to decades, news, financial statements, analyst ratings and the option chain, and the gainers, losers, most active and fund boards.

Canonical page: https://okdata.online/apis/yahoo_finance/

7 endpoints, $0.0035 per call. Region: Global. No Yahoo Finance login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Yahoo Finance quote](https://okdata.online/apis/yahoo_finance/quotes/get/) | `yahoo_finance.get.quote` | Quote | $0.0035 per call |
| [Yahoo Finance price history](https://okdata.online/apis/yahoo_finance/prices/history/) | `yahoo_finance.history.prices` | PricePoint[] | $0.0035 per call · about 21 results per page |
| [Yahoo Finance news for a ticker](https://okdata.online/apis/yahoo_finance/news/list/) | `yahoo_finance.list.news` | NewsArticle[] | $0.0035 per call · about 10 results per page |
| [Yahoo Finance financial statements](https://okdata.online/apis/yahoo_finance/financials/list/) | `yahoo_finance.list.financial_statements` | FinancialReport[] | $0.0035 per call · about 16 results per page |
| [Yahoo Finance analyst ratings](https://okdata.online/apis/yahoo_finance/analyst_ratings/list/) | `yahoo_finance.list.analyst_ratings` | FinancialReport[] | $0.0035 per call · about 100 results per page |
| [Yahoo Finance option chain](https://okdata.online/apis/yahoo_finance/options/list/) | `yahoo_finance.list.option_chain` | Quote[] | $0.0035 per call · about 80 results per page |
| [Yahoo Finance screener boards](https://okdata.online/apis/yahoo_finance/tickers/trending/) | `yahoo_finance.trending.tickers` | Quote[] | $0.0035 per call · about 10 results per page |

## Good for

- Competitor monitoring: `yahoo_finance.get.quote`, `yahoo_finance.list.news`, `yahoo_finance.list.financial_statements`, `yahoo_finance.list.analyst_ratings`
- Trend research: `yahoo_finance.get.quote`, `yahoo_finance.history.prices`, `yahoo_finance.list.analyst_ratings`, `yahoo_finance.list.option_chain`, `yahoo_finance.trending.tickers`
- Content research: `yahoo_finance.list.news`
