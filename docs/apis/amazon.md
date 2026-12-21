# Amazon API

> Product search, details, reviews and Best Sellers lists, in 22 Amazon stores.

Canonical page: https://okdata.online/apis/amazon/

9 endpoints, $0.016 to $0.035 per call. Region: Global. No Amazon login or cookies needed.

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

## Good for

- Product research: `amazon.products.search`, `amazon.products.get`, `amazon.products.reviews.list`, `amazon.bestsellers.list`, `amazon.categories.products.list`, `amazon.products.offers.list`, `amazon.sellers.products.list`, `amazon.products.stock.get`, `amazon.keywords.volume.list`
- Competitor monitoring: `amazon.products.search`, `amazon.products.get`, `amazon.products.offers.list`, `amazon.sellers.products.list`, `amazon.products.stock.get`
- Word of mouth: `amazon.products.reviews.list`
- Trend research: `amazon.bestsellers.list`, `amazon.categories.products.list`, `amazon.keywords.volume.list`
