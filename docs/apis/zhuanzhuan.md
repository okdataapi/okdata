# Zhuanzhuan (转转) API

> China's second-hand marketplace for phones and electronics, with official inspection and trade-in: inspected listings and their reports, sellers' pages, a model's resale prices and buyer reviews, trade-in quotes and the gold trade-in price.

Canonical page: https://okdata.online/apis/zhuanzhuan/

9 endpoints, $0.007 to $0.06 per call. Region: Mainland China. No Zhuanzhuan (转转) login or cookies needed.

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

## Good for

- Product research: `zhuanzhuan.search.products`, `zhuanzhuan.get.product`, `zhuanzhuan.list.seller_products`, `zhuanzhuan.search.models`, `zhuanzhuan.history.model_prices`, `zhuanzhuan.list.model_reviews`
- Competitor monitoring: `zhuanzhuan.search.products`, `zhuanzhuan.get.seller`, `zhuanzhuan.list.seller_products`
- Trend research: `zhuanzhuan.history.model_prices`, `zhuanzhuan.get.gold_price`, `zhuanzhuan.list.trends`
- Word of mouth: `zhuanzhuan.list.model_reviews`
