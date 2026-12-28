# Trendyol API

> Turkey's biggest marketplace: product search, a product's details and every seller's offer for it, reviews, what buyers also bought, the search filters for a word, a store's profile, products and every review of them, a category's or brand's best sellers, a category's top 100, the category tree, a product's daily prices, its questions and similar products, how buyers rated a store's service, and the trending searches.

Canonical page: https://okdata.online/apis/trendyol/

17 endpoints, $0.0025 to $0.035 per call. Region: Global. No Trendyol login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Trendyol product search](https://okdata.online/apis/trendyol/products/search/) | `trendyol.search.products` | Product[] | $0.022 per call · about 36 products per page |
| [Trendyol product details](https://okdata.online/apis/trendyol/products/get/) | `trendyol.get.product` | Product | $0.0025 per call |
| [Trendyol sellers of a product](https://okdata.online/apis/trendyol/products/offers/list/) | `trendyol.list.product_offers` | Product[] | $0.0025 per call · about 30 products per page |
| [Trendyol product reviews](https://okdata.online/apis/trendyol/products/reviews/list/) | `trendyol.list.product_reviews` | Review[] | $0.022 per call · about 30 reviews per page |
| [Trendyol search filters](https://okdata.online/apis/trendyol/filters/list/) | `trendyol.list.search_filters` | SearchFilter[] | $0.007 per call · about 200 results per page |
| [Trendyol store profile](https://okdata.online/apis/trendyol/shops/get/) | `trendyol.get.shop` | Shop | $0.009 per call |
| [Trendyol store products](https://okdata.online/apis/trendyol/shops/products/list/) | `trendyol.list.shop_products` | Product[] | $0.022 per call · about 36 products per page |
| [Trendyol category and brand products](https://okdata.online/apis/trendyol/categories/products/list/) | `trendyol.list.category_products` | Product[] | $0.022 per call · about 36 products per page |
| [Trendyol trending searches](https://okdata.online/apis/trendyol/keywords/trending/) | `trendyol.trending.keywords` | Trend[] | $0.007 per call · about 10 board entries per page |
| [Trendyol bought together](https://okdata.online/apis/trendyol/products/bought_together/list/) | `trendyol.list.bought_together` | Product[] | $0.009 per call · about 20 products per page |
| [Trendyol category top 100](https://okdata.online/apis/trendyol/categories/rankings/list/) | `trendyol.list.category_rankings` | Product[] | $0.009 per call · about 20 products per page |
| [Reviews of a Trendyol store's products](https://okdata.online/apis/trendyol/shops/product_reviews/list/) | `trendyol.list.shop_product_reviews` | Review[] | $0.007 per call · about 20 reviews per page |
| [Trendyol categories](https://okdata.online/apis/trendyol/categories/list/) | `trendyol.list.categories` | ProductCategory[] | $0.007 per call · about 19 results per page |
| [Trendyol daily price history](https://okdata.online/apis/trendyol/products/prices/history/) | `trendyol.history.product_prices` | PriceQuote | $0.035 per call |
| [Trendyol product questions](https://okdata.online/apis/trendyol/products/questions/list/) | `trendyol.list.product_questions` | Question[] | $0.012 per call · about 20 results per page |
| [Trendyol similar products](https://okdata.online/apis/trendyol/products/related/) | `trendyol.related.products` | Product[] | $0.009 per call · about 20 products per page |
| [Trendyol store service ratings](https://okdata.online/apis/trendyol/shops/reviews/list/) | `trendyol.list.shop_reviews` | Review[] | $0.007 per call · about 20 reviews per page |

## Good for

- Product research: `trendyol.search.products`, `trendyol.get.product`, `trendyol.list.product_offers`, `trendyol.list.product_reviews`, `trendyol.list.search_filters`, `trendyol.list.shop_products`, `trendyol.list.category_products`, `trendyol.trending.keywords`, `trendyol.list.bought_together`, `trendyol.list.category_rankings`, `trendyol.list.categories`, `trendyol.history.product_prices`, `trendyol.list.product_questions`, `trendyol.related.products`
- Competitor monitoring: `trendyol.search.products`, `trendyol.list.product_offers`, `trendyol.list.search_filters`, `trendyol.get.shop`, `trendyol.list.shop_products`, `trendyol.list.category_products`, `trendyol.list.bought_together`, `trendyol.list.shop_product_reviews`, `trendyol.history.product_prices`, `trendyol.related.products`, `trendyol.list.shop_reviews`
- Word of mouth: `trendyol.list.product_reviews`, `trendyol.list.shop_product_reviews`, `trendyol.list.product_questions`, `trendyol.list.shop_reviews`
- Trend research: `trendyol.trending.keywords`, `trendyol.list.category_rankings`
