# Trendyol API

> Turkey's biggest marketplace: product search, a product's details and every seller's offer for it, reviews, the search filters for a word, a store's profile and products, a category's or brand's best sellers, and the trending searches.

Canonical page: https://okdata.online/apis/trendyol/

9 endpoints, $0.0025 to $0.022 per call. Region: Global. No Trendyol login or cookies needed.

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

## Good for

- Product research: `trendyol.search.products`, `trendyol.get.product`, `trendyol.list.product_offers`, `trendyol.list.product_reviews`, `trendyol.list.search_filters`, `trendyol.list.shop_products`, `trendyol.list.category_products`, `trendyol.trending.keywords`
- Competitor monitoring: `trendyol.search.products`, `trendyol.list.product_offers`, `trendyol.list.search_filters`, `trendyol.get.shop`, `trendyol.list.shop_products`, `trendyol.list.category_products`
- Word of mouth: `trendyol.list.product_reviews`
- Trend research: `trendyol.trending.keywords`
