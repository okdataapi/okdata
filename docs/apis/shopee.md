# Shopee API

> The leading marketplace of Southeast Asia, Taiwan and Latin America: product search and details, buyer reviews, shops and trending searches.

Canonical page: https://okdata.online/apis/shopee/

3 endpoints, $0.0025 to $0.075 per call. Region: Global. No Shopee login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Shopee trending searches](https://okdata.online/apis/shopee/trends/list/) | `shopee.trends.list` | Trend[] | $0.0025 per call · about 35 board entries per page |
| [Shopee review counts by variant](https://okdata.online/apis/shopee/products/reviews/variants/list/) | `shopee.list.review_counts_by_variant` | ReviewSummary[] | $0.075 per call · about 200 results per page |
| [Shopee shop categories](https://okdata.online/apis/shopee/shops/categories/list/) | `shopee.list.shop_categories` | SearchFilter[] | $0.075 per call · about 50 results per page |

## Good for

- Trend research: `shopee.trends.list`
- Product research: `shopee.trends.list`, `shopee.list.review_counts_by_variant`, `shopee.list.shop_categories`
- Word of mouth: `shopee.list.review_counts_by_variant`
- Competitor monitoring: `shopee.list.shop_categories`
