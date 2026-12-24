# Crypto API

> Tokens: a token's price now and its recent price history, the top 20 tokens by market value, 24-hour traded value or change (all tokens or a category such as AI, DeFi, layer 1, layer 2 or meme), a token's supply today and day by day, the exchanges that list it, and crypto news from 13 outlets.

Canonical page: https://okdata.online/apis/crypto/

7 endpoints, $0.0035 to $0.022 per call. Region: Global. No Crypto login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Token price](https://okdata.online/apis/crypto/quotes/get/) | `crypto.get.quote` | Quote | $0.0035 per call |
| [Token price history](https://okdata.online/apis/crypto/prices/history/) | `crypto.history.prices` | PricePoint[] | $0.0035 per call · about 30 results per page |
| [Token rankings](https://okdata.online/apis/crypto/tokens/trending/) | `crypto.trending.tokens` | Quote[] | $0.022 per call · about 20 results per page |
| [Token supply](https://okdata.online/apis/crypto/supply/get/) | `crypto.get.supply` | FinancialReport | $0.022 per call |
| [Token exchange listings](https://okdata.online/apis/crypto/listings/get/) | `crypto.get.listings` | FinancialReport | $0.022 per call |
| [Crypto news](https://okdata.online/apis/crypto/news/list/) | `crypto.list.news` | NewsArticle[] | $0.012 per call · about 20 results per page |
| [Token supply history](https://okdata.online/apis/crypto/supply/history/) | `crypto.history.supply` | FinancialReport[] | $0.022 per call · about 90 results per page |

## Good for

- Trend research: `crypto.get.quote`, `crypto.history.prices`, `crypto.trending.tokens`, `crypto.get.supply`, `crypto.get.listings`, `crypto.list.news`, `crypto.history.supply`
- Competitor monitoring: `crypto.get.listings`
- Content research: `crypto.list.news`
