# PriceQuote

> A price a marketplace quotes for something and how it moved: what a phone model sold for or is listed at second-hand, the most a trade-in pays for a model, or gold's trade-in price per gram.

Canonical page: https://okdata.online/docs/objects/price_quote/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | What is priced: the model's ID (give it to the model endpoints), or gold. |
| `name` | string | Its name as the marketplace shows it. |
| `type` | string | deal: what it sold for; listing: what it is on sale for; trade_in: what the marketplace pays for it. |
| `currency` | string \| null | ISO 4217 currency code. |
| `unit` | string | What one price is for: an item, or a gram (gold). |
| `price` | number \| null | The latest price: the series' latest point, or the quote itself; for a model's trade-in, the most it pays, or on a quote and the trade-in market its reference price (the last four weeks' trade-ins, weighted). |
| `price_min` | number \| null | The lowest price over the period the series covers, where given. |
| `price_max` | number \| null | The highest price over the period the series covers, where given. |
| `quoted_at` | string \| null | When the price was quoted, ISO 8601 in UTC, where given. |
| `history` | QuotePoint[] | The price over time, oldest first: weekly for a model, daily for gold and on the trade-in market; empty where none is given. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### QuotePoint

| Field | Type | Description |
|---|---|---|
| `date` | string | The day, YYYY-MM-DD; for a weekly series, the week's first day. |
| `price` | number \| null | The price that day, or the week's average, in the quote's currency. |
| `price_min` | number \| null | The week's lowest price; null in a daily series. |
| `price_max` | number \| null | The week's highest price; null in a daily series. |

## Endpoints that return a PriceQuote

- [Zhuanzhuan trade-in model search](https://okdata.online/apis/zhuanzhuan/models/search/) (`zhuanzhuan.search.models`): $0.06 per call · about 50 results per page
- [Zhuanzhuan model resale prices](https://okdata.online/apis/zhuanzhuan/models/prices/history/) (`zhuanzhuan.history.model_prices`): $0.035 per call · about 2 results per page
- [Zhuanzhuan gold trade-in price](https://okdata.online/apis/zhuanzhuan/gold/price/get/) (`zhuanzhuan.get.gold_price`): $0.035 per call
- [Zhuanzhuan trade-in market](https://okdata.online/apis/zhuanzhuan/trade_in/market/list/) (`zhuanzhuan.list.trade_in_market`): $0.06 per call · about 20 results per page
- [Zhuanzhuan trade-in price table](https://okdata.online/apis/zhuanzhuan/trade_in/prices/list/) (`zhuanzhuan.list.trade_in_prices`): $0.06 per call · about 4000 results per page
- [Zhuanzhuan model trade-in quote](https://okdata.online/apis/zhuanzhuan/trade_in/quote/get/) (`zhuanzhuan.get.trade_in_quote`): $0.035 per call
- [Zhuanzhuan hot trade-in models](https://okdata.online/apis/zhuanzhuan/trade_in/models/trending/) (`zhuanzhuan.trending.trade_in_models`): $0.06 per call · about 10 results per page
- [Zhuanzhuan best-selling models](https://okdata.online/apis/zhuanzhuan/bestsellers/list/) (`zhuanzhuan.list.bestsellers`): $0.06 per call · about 20 results per page
- [Trendyol daily price history](https://okdata.online/apis/trendyol/products/prices/history/) (`trendyol.history.product_prices`): $0.035 per call
