# PricePoint

> One point of a price series: a bar of a price chart (open, high, low, close and volume), a price at one moment, or one trade.

Canonical page: https://okdata.online/docs/objects/price_point/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `symbol` | string | What is priced: the ticker or token symbol, or the market of a prediction-market trade (its slug). |
| `name` | string \| null | For a prediction-market trade, the outcome traded. |
| `at` | string | The start of the bar, the moment of the price, or when the trade happened, ISO 8601 in UTC. |
| `price` | number \| null | The close of the bar, the price at that moment, or the price of the trade. |
| `open` | number \| null | The open of the bar. |
| `high` | number \| null | The high of the bar. |
| `low` | number \| null | The low of the bar. |
| `volume` | number \| null | Units traded in the bar, or the size of the trade. |
| `side` | string \| null | buy or sell, for a trade. |
| `currency` | string \| null | ISO 4217 currency code of the prices, where known. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a PricePoint

- [Yahoo Finance price history](https://okdata.online/apis/yahoo_finance/prices/history/) (`yahoo_finance.history.prices`): $0.0035 per call · about 21 results per page
- [Token price history](https://okdata.online/apis/crypto/prices/history/) (`crypto.history.prices`): $0.0035 per call · about 30 results per page
- [Polymarket market trades](https://okdata.online/apis/polymarket/markets/trades/list/) (`polymarket.list.trades`): $0.016 per call · about 50 results per page
