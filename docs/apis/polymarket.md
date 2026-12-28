# Polymarket API

> The prediction market: events and markets with the price of each outcome (the chance the market gives it), traded value and liquidity, a market's latest trades, the series its events belong to, and every sport and league it has markets on. Who traded is never given.

Canonical page: https://okdata.online/apis/polymarket/

9 endpoints, $0.0025 to $0.016 per call. Region: Global. No Polymarket login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Polymarket events](https://okdata.online/apis/polymarket/events/list/) | `polymarket.list.events` | PredictionMarket[] | $0.016 per call · about 20 results per page |
| [Polymarket markets](https://okdata.online/apis/polymarket/markets/list/) | `polymarket.list.markets` | PredictionMarket[] | $0.016 per call · about 20 results per page |
| [Polymarket market trades](https://okdata.online/apis/polymarket/markets/trades/list/) | `polymarket.list.trades` | PricePoint[] | $0.016 per call · about 50 results per page |
| [Polymarket market](https://okdata.online/apis/polymarket/markets/get/) | `polymarket.get.market` | PredictionMarket | $0.0025 per call |
| [Polymarket order book](https://okdata.online/apis/polymarket/markets/order_book/get/) | `polymarket.get.order_book` | Quote | $0.005 per call |
| [Polymarket event](https://okdata.online/apis/polymarket/events/get/) | `polymarket.get.event` | PredictionMarket | $0.0025 per call |
| [Polymarket tags](https://okdata.online/apis/polymarket/tags/list/) | `polymarket.list.tags` | Topic[] | $0.007 per call · about 50 results per page |
| [Polymarket sports and leagues](https://okdata.online/apis/polymarket/sports/list/) | `polymarket.list.sports` | Topic[] | $0.007 per call · about 500 results per page |
| [Polymarket series](https://okdata.online/apis/polymarket/series/list/) | `polymarket.list.series` | Topic[] | $0.016 per call · about 20 results per page |

## Good for

- Trend research: `polymarket.list.events`, `polymarket.list.markets`, `polymarket.list.trades`, `polymarket.get.market`, `polymarket.get.order_book`, `polymarket.get.event`, `polymarket.list.tags`, `polymarket.list.sports`, `polymarket.list.series`
