# Shopee API

> The leading marketplace of Southeast Asia, Taiwan and Latin America: product search and details, buyer reviews, shops and trending searches.

Canonical page: https://okdata.online/apis/shopee/

6 endpoints, $0.0012 to $0.027 per call. Region: Global. No Shopee login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Shopee product search](https://okdata.online/apis/shopee/products/search/) | `shopee.products.search` | Product[] | $0.013 per call · about 20 products per page |
| [Shopee product details](https://okdata.online/apis/shopee/products/get/) | `shopee.products.get` | Product | $0.003 per call |
| [Shopee product reviews](https://okdata.online/apis/shopee/products/reviews/list/) | `shopee.products.reviews.list` | Review[] | $0.027 per call · about 20 reviews per page |
| [Shopee shop profile](https://okdata.online/apis/shopee/shops/get/) | `shopee.shops.get` | Shop | $0.0012 per call |
| [Shopee shop products](https://okdata.online/apis/shopee/shops/products/list/) | `shopee.shops.products.list` | Product[] | $0.003 per call · about 20 products per page |
| [Shopee trending searches](https://okdata.online/apis/shopee/trends/list/) | `shopee.trends.list` | Trend[] | $0.0012 per call · about 35 board entries per page |

## Good for

- Product research: `shopee.products.search`, `shopee.products.get`, `shopee.products.reviews.list`, `shopee.shops.products.list`, `shopee.trends.list`
- Competitor monitoring: `shopee.products.search`, `shopee.products.get`, `shopee.shops.get`, `shopee.shops.products.list`
- Word of mouth: `shopee.products.reviews.list`
- Trend research: `shopee.trends.list`
