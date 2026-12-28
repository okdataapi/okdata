# Zhuanzhuan (转转) API

> China's second-hand marketplace for phones and electronics, with official inspection and trade-in: inspected listings and their reports, sellers' pages, a model's resale prices, buyer reviews, latest purchases and inspection records, trade-in quotes, the trade-in market and price table, completed trade-ins, the most traded-in models, the faults that lower a price, the gold trade-in price, the best-selling models, new arrivals, other units of a listing's model and the category, brand and model directory.

Canonical page: https://okdata.online/apis/zhuanzhuan/

21 endpoints, $0.007 to $0.06 per call. Region: Mainland China. No Zhuanzhuan (转转) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Zhuanzhuan inspected listing search](https://okdata.online/apis/zhuanzhuan/products/search/) | `zhuanzhuan.search.products` | Product[] | $0.06 per call · about 16 products per page |
| [Zhuanzhuan listing and inspection report](https://okdata.online/apis/zhuanzhuan/products/get/) | `zhuanzhuan.get.product` | Product | $0.035 per call |
| [Zhuanzhuan seller](https://okdata.online/apis/zhuanzhuan/sellers/get/) | `zhuanzhuan.get.seller` | Account | $0.012 per call |
| [Zhuanzhuan seller listings](https://okdata.online/apis/zhuanzhuan/sellers/products/list/) | `zhuanzhuan.list.seller_products` | Product[] | $0.06 per call · about 16 products per page |
| [Zhuanzhuan trade-in model search](https://okdata.online/apis/zhuanzhuan/models/search/) | `zhuanzhuan.search.models` | PriceQuote[] | $0.06 per call · about 50 results per page |
| [Zhuanzhuan model resale prices](https://okdata.online/apis/zhuanzhuan/models/prices/history/) | `zhuanzhuan.history.model_prices` | PriceQuote[] | $0.035 per call · about 2 results per page |
| [Zhuanzhuan model buyer reviews](https://okdata.online/apis/zhuanzhuan/models/reviews/list/) | `zhuanzhuan.list.model_reviews` | Review[] | $0.035 per call · about 23 reviews per page |
| [Zhuanzhuan gold trade-in price](https://okdata.online/apis/zhuanzhuan/gold/price/get/) | `zhuanzhuan.get.gold_price` | PriceQuote | $0.035 per call |
| [Zhuanzhuan search hot words](https://okdata.online/apis/zhuanzhuan/trends/list/) | `zhuanzhuan.list.trends` | Trend[] | $0.007 per call · about 20 board entries per page |
| [Zhuanzhuan model purchases](https://okdata.online/apis/zhuanzhuan/models/deals/list/) | `zhuanzhuan.list.model_deals` | PricePoint[] | $0.06 per call · about 40 results per page |
| [Zhuanzhuan model inspection records](https://okdata.online/apis/zhuanzhuan/models/inspections/list/) | `zhuanzhuan.list.model_inspections` | Snippet[] | $0.06 per call · about 40 results per page |
| [Zhuanzhuan completed trade-ins](https://okdata.online/apis/zhuanzhuan/trade_in/deals/list/) | `zhuanzhuan.list.trade_in_deals` | PricePoint[] | $0.06 per call · about 10 results per page |
| [Zhuanzhuan trade-in market](https://okdata.online/apis/zhuanzhuan/trade_in/market/list/) | `zhuanzhuan.list.trade_in_market` | PriceQuote[] | $0.06 per call · about 20 results per page |
| [Zhuanzhuan trade-in price table](https://okdata.online/apis/zhuanzhuan/trade_in/prices/list/) | `zhuanzhuan.list.trade_in_prices` | PriceQuote[] | $0.06 per call · about 4000 results per page |
| [Zhuanzhuan model trade-in quote](https://okdata.online/apis/zhuanzhuan/trade_in/quote/get/) | `zhuanzhuan.get.trade_in_quote` | PriceQuote | $0.035 per call |
| [Zhuanzhuan hot trade-in models](https://okdata.online/apis/zhuanzhuan/trade_in/models/trending/) | `zhuanzhuan.trending.trade_in_models` | PriceQuote[] | $0.06 per call · about 10 results per page |
| [Zhuanzhuan faults that lower trade-in prices](https://okdata.online/apis/zhuanzhuan/trade_in/defects/list/) | `zhuanzhuan.list.trade_in_defects` | Snippet[] | $0.06 per call · about 8 results per page |
| [Zhuanzhuan best-selling models](https://okdata.online/apis/zhuanzhuan/bestsellers/list/) | `zhuanzhuan.list.bestsellers` | PriceQuote[] | $0.06 per call · about 20 results per page |
| [Zhuanzhuan new arrivals](https://okdata.online/apis/zhuanzhuan/products/new/list/) | `zhuanzhuan.list.new_products` | Product[] | $0.06 per call · about 10 products per page |
| [Zhuanzhuan same model on sale](https://okdata.online/apis/zhuanzhuan/products/offers/list/) | `zhuanzhuan.list.product_offers` | Product[] | $0.06 per call · about 10 products per page |
| [Zhuanzhuan categories, brands and models](https://okdata.online/apis/zhuanzhuan/categories/list/) | `zhuanzhuan.list.categories` | ProductCategory[] | $0.007 per call · about 100 results per page |

## Good for

- Product research: `zhuanzhuan.search.products`, `zhuanzhuan.get.product`, `zhuanzhuan.list.seller_products`, `zhuanzhuan.search.models`, `zhuanzhuan.history.model_prices`, `zhuanzhuan.list.model_reviews`, `zhuanzhuan.list.model_deals`, `zhuanzhuan.list.model_inspections`, `zhuanzhuan.list.trade_in_deals`, `zhuanzhuan.list.trade_in_market`, `zhuanzhuan.list.trade_in_prices`, `zhuanzhuan.get.trade_in_quote`, `zhuanzhuan.trending.trade_in_models`, `zhuanzhuan.list.trade_in_defects`, `zhuanzhuan.list.bestsellers`, `zhuanzhuan.list.new_products`, `zhuanzhuan.list.product_offers`, `zhuanzhuan.list.categories`
- Competitor monitoring: `zhuanzhuan.search.products`, `zhuanzhuan.get.seller`, `zhuanzhuan.list.seller_products`, `zhuanzhuan.list.product_offers`
- Trend research: `zhuanzhuan.history.model_prices`, `zhuanzhuan.get.gold_price`, `zhuanzhuan.list.trends`, `zhuanzhuan.list.model_deals`, `zhuanzhuan.list.trade_in_market`, `zhuanzhuan.get.trade_in_quote`, `zhuanzhuan.trending.trade_in_models`, `zhuanzhuan.list.bestsellers`, `zhuanzhuan.list.new_products`
- Word of mouth: `zhuanzhuan.list.model_reviews`, `zhuanzhuan.list.trade_in_deals`
