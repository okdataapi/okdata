# Amazon API

> Product search, details, reviews and Best Sellers lists in 22 Amazon stores, review summaries, Today's Deals in 18, and amazon.com sellers and search suggestions.

Canonical page: https://okdata.online/apis/amazon/

18 endpoints, $0.0025 to $0.60 per call. Region: Global. No Amazon login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Amazon product search](https://okdata.online/apis/amazon/products/search/) | `amazon.products.search` | Product[] | $0.022 per call · about 48 products per page |
| [Amazon product details](https://okdata.online/apis/amazon/products/get/) | `amazon.products.get` | Product | $0.022 per call |
| [Amazon product reviews](https://okdata.online/apis/amazon/products/reviews/list/) | `amazon.products.reviews.list` | Review[] | $0.022 per call · about 10 reviews per page |
| [Amazon Best Sellers](https://okdata.online/apis/amazon/bestsellers/list/) | `amazon.bestsellers.list` | Product[] | $0.022 per call · about 50 products per page |
| [Amazon category products](https://okdata.online/apis/amazon/categories/products/list/) | `amazon.categories.products.list` | Product[] | $0.035 per call · about 48 products per page |
| [Amazon product offers](https://okdata.online/apis/amazon/products/offers/list/) | `amazon.products.offers.list` | Sku[] | $0.016 per call · about 10 results per page |
| [Amazon seller products](https://okdata.online/apis/amazon/sellers/products/list/) | `amazon.sellers.products.list` | Product[] | $0.022 per call · about 16 products per page |
| [Amazon product stock](https://okdata.online/apis/amazon/products/stock/get/) | `amazon.products.stock.get` | Sku | $0.016 per call |
| [Amazon keyword search volume](https://okdata.online/apis/amazon/keywords/volume/list/) | `amazon.keywords.volume.list` | KeywordRelated[] | $0.028 per call · about 20 results per page |
| [Amazon product ranked keywords](https://okdata.online/apis/amazon/products/keywords/list/) | `amazon.list.ranked_keywords` | KeywordRank[] | $0.60 per call · about 20 results per page |
| [Amazon shared keywords of products](https://okdata.online/apis/amazon/keywords/intersections/list/) | `amazon.list.keyword_intersections` | KeywordRank[] | $0.028 per call · about 100 results per page |
| [Amazon seller feedback](https://okdata.online/apis/amazon/sellers/reviews/list/) | `amazon.list.seller_reviews` | Review[] | $0.0035 per call · about 5 reviews per page |
| [Amazon creator storefront](https://okdata.online/apis/amazon/creators/storefront/get/) | `amazon.get.creator_storefront` | Shop | $0.005 per call |
| [Amazon Today's Deals](https://okdata.online/apis/amazon/deals/list/) | `amazon.list.deals` | Product[] | $0.0025 per call · about 30 products per page |
| [Amazon search suggestions](https://okdata.online/apis/amazon/suggestions/list/) | `amazon.list.search_suggestions` | Trend[] | $0.0025 per call · about 10 board entries per page |
| [Amazon Best Sellers categories](https://okdata.online/apis/amazon/bestsellers/categories/list/) | `amazon.list.bestseller_categories` | ProductCategory[] | $0.0025 per call · about 40 results per page |
| [Amazon product review summary](https://okdata.online/apis/amazon/products/review_summary/get/) | `amazon.get.product_review_summary` | ReviewSummary | $0.035 per call |
| [Amazon seller profile](https://okdata.online/apis/amazon/sellers/get/) | `amazon.get.seller` | Shop | $0.0025 per call |

## Good for

- Product research: `amazon.products.search`, `amazon.products.get`, `amazon.products.reviews.list`, `amazon.bestsellers.list`, `amazon.categories.products.list`, `amazon.products.offers.list`, `amazon.sellers.products.list`, `amazon.products.stock.get`, `amazon.keywords.volume.list`, `amazon.list.ranked_keywords`, `amazon.list.keyword_intersections`, `amazon.get.creator_storefront`, `amazon.list.deals`, `amazon.list.search_suggestions`, `amazon.list.bestseller_categories`, `amazon.get.product_review_summary`
- Competitor monitoring: `amazon.products.search`, `amazon.products.get`, `amazon.products.offers.list`, `amazon.sellers.products.list`, `amazon.products.stock.get`, `amazon.list.ranked_keywords`, `amazon.list.keyword_intersections`, `amazon.list.seller_reviews`, `amazon.list.deals`, `amazon.get.seller`
- Word of mouth: `amazon.products.reviews.list`, `amazon.list.seller_reviews`, `amazon.get.product_review_summary`
- Trend research: `amazon.bestsellers.list`, `amazon.categories.products.list`, `amazon.keywords.volume.list`, `amazon.list.search_suggestions`
- Creator discovery: `amazon.get.creator_storefront`
