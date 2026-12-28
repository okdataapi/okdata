# Shopee API

> The leading marketplace of Southeast Asia, Taiwan and Latin America: product search and details, buyer reviews, shops and the official-shop directory, flash sales, trending searches and search suggestions.

Canonical page: https://okdata.online/apis/shopee/

11 endpoints, $0.0025 to $0.075 per call. Region: Global. No Shopee login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Shopee product search](https://okdata.online/apis/shopee/products/search/) | `shopee.products.search` | Product[] | $0.016 per call · about 20 products per page |
| [Shopee product details](https://okdata.online/apis/shopee/products/get/) | `shopee.products.get` | Product | $0.0035 per call |
| [Shopee product reviews](https://okdata.online/apis/shopee/products/reviews/list/) | `shopee.products.reviews.list` | Review[] | $0.035 per call · about 20 reviews per page |
| [Shopee shop profile](https://okdata.online/apis/shopee/shops/get/) | `shopee.shops.get` | Shop | $0.0025 per call |
| [Shopee shop products](https://okdata.online/apis/shopee/shops/products/list/) | `shopee.shops.products.list` | Product[] | $0.0035 per call · about 20 products per page |
| [Shopee trending searches](https://okdata.online/apis/shopee/trends/list/) | `shopee.trends.list` | Trend[] | $0.0025 per call · about 35 board entries per page |
| [Shopee review counts by variant](https://okdata.online/apis/shopee/products/reviews/variants/list/) | `shopee.list.review_counts_by_variant` | ReviewSummary[] | $0.075 per call · about 200 results per page |
| [Shopee shop categories](https://okdata.online/apis/shopee/shops/categories/list/) | `shopee.list.shop_categories` | SearchFilter[] | $0.075 per call · about 50 results per page |
| [Shopee search suggestions](https://okdata.online/apis/shopee/suggestions/list/) | `shopee.list.search_suggestions` | Trend[] | $0.0025 per call · about 10 board entries per page |
| [Shopee flash sale](https://okdata.online/apis/shopee/flash_sales/list/) | `shopee.list.flash_sales` | Product[] | $0.035 per call · about 16 products per page |
| [Shopee official shops (Shopee Mall)](https://okdata.online/apis/shopee/shops/official/list/) | `shopee.list.official_shops` | Shop[] | $0.06 per call · about 100 results per page |

## Good for

- Product research: `shopee.products.search`, `shopee.products.get`, `shopee.products.reviews.list`, `shopee.shops.products.list`, `shopee.trends.list`, `shopee.list.review_counts_by_variant`, `shopee.list.shop_categories`, `shopee.list.search_suggestions`, `shopee.list.flash_sales`
- Competitor monitoring: `shopee.products.search`, `shopee.products.get`, `shopee.shops.get`, `shopee.shops.products.list`, `shopee.list.shop_categories`, `shopee.list.flash_sales`, `shopee.list.official_shops`
- Word of mouth: `shopee.products.reviews.list`, `shopee.list.review_counts_by_variant`
- Trend research: `shopee.trends.list`, `shopee.list.search_suggestions`
