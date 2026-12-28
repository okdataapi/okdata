# AliExpress API

> Product search and details, buyer reviews and their summary, and store ratings, priced in US dollars.

Canonical page: https://okdata.online/apis/aliexpress/

5 endpoints, $0.0025 to $0.022 per call. Region: Global. No AliExpress login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [AliExpress product search](https://okdata.online/apis/aliexpress/products/search/) | `aliexpress.products.search` | Product[] | $0.022 per call · about 20 products per page |
| [AliExpress product details](https://okdata.online/apis/aliexpress/products/get/) | `aliexpress.products.get` | Product | $0.0035 per call |
| [AliExpress product reviews](https://okdata.online/apis/aliexpress/products/reviews/list/) | `aliexpress.products.reviews.list` | Review[] | $0.0025 per call · about 20 reviews per page |
| [AliExpress product review summary](https://okdata.online/apis/aliexpress/products/review_summary/get/) | `aliexpress.get.product_review_summary` | ReviewSummary | $0.0035 per call |
| [AliExpress store ratings](https://okdata.online/apis/aliexpress/shops/get/) | `aliexpress.get.shop` | Shop | $0.0035 per call |

## Good for

- Product research: `aliexpress.products.search`, `aliexpress.products.get`, `aliexpress.products.reviews.list`, `aliexpress.get.product_review_summary`
- Competitor monitoring: `aliexpress.products.search`, `aliexpress.get.shop`
- Word of mouth: `aliexpress.products.reviews.list`, `aliexpress.get.product_review_summary`
