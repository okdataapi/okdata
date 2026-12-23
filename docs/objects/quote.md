# Quote

> The latest market data for a stock, fund, index, token or option contract: price, change, volume and market value.

Canonical page: https://okdata.online/docs/objects/quote/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string \| null | What to pass to the platform's other endpoints: the ticker on Yahoo Finance; for a token, its id (bitcoin, usd-coin), where given. |
| `rank` | integer \| null | Position in a ranking or list, from 1; null for a lookup. |
| `symbol` | string | The ticker, contract or token symbol. |
| `name` | string \| null | The name: the company, fund or token; for an option contract, the underlying, expiry, strike and call or put. |
| `type` | string \| null | equity, etf, mutualfund, index, cryptocurrency…; call or put for an option contract. |
| `exchange` | string \| null | Where it trades, as the platform names it. |
| `currency` | string \| null | ISO 4217 currency code of the prices. |
| `price` | number \| null | The last price, in currency. |
| `change` | number \| null | Change since the previous close, in currency. |
| `change_pct` | number \| null | The same change in percent (1.5 is 1.5%). |
| `bid` | number \| null | The best bid, where given. |
| `ask` | number \| null | The best ask, where given. |
| `volume` | number \| null | Units traded today: shares or contracts; for a token, the value traded in the last 24 hours, in currency. |
| `market_cap` | number \| null | Market value, in currency. |
| `at` | string \| null | When the price is from, ISO 8601 in UTC, where given. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a Quote

- [Yahoo Finance quote](https://okdata.online/apis/yahoo_finance/quotes/get/) (`yahoo_finance.get.quote`): $0.0035 per call
- [Yahoo Finance option chain](https://okdata.online/apis/yahoo_finance/options/list/) (`yahoo_finance.list.option_chain`): $0.0035 per call · about 80 results per page
- [Yahoo Finance screener boards](https://okdata.online/apis/yahoo_finance/tickers/trending/) (`yahoo_finance.trending.tickers`): $0.0035 per call · about 10 results per page
- [Token price](https://okdata.online/apis/crypto/quotes/get/) (`crypto.get.quote`): $0.0035 per call
- [Token rankings](https://okdata.online/apis/crypto/tokens/trending/) (`crypto.trending.tokens`): $0.022 per call · about 20 results per page
- [Polymarket order book](https://okdata.online/apis/polymarket/markets/order_book/get/) (`polymarket.get.order_book`): $0.005 per call
- [Shanghai Gold Exchange prices](https://okdata.online/apis/all/gold/prices/) (`all.list.gold_prices`): $0.0025 per call · about 11 results per page
- [Crude oil price: WTI or Brent](https://okdata.online/apis/all/crude_oil/get/) (`all.get.crude_oil_price`): $0.0025 per call
- [A Chinese bank's exchange rates](https://okdata.online/apis/all/exchange_rates/list/) (`all.list.bank_exchange_rates`): $0.0025 per call · about 50 results per page
