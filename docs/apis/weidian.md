# Weidian (微店) API

> China's storefront app for small sellers and brands, shared through WeChat: a product with every option's price and stock, its buyer reviews, a shop's profile and the shop's products.

Canonical page: https://okdata.online/apis/weidian/

4 endpoints, $0.0025 to $0.045 per call. Region: Mainland China. No Weidian (微店) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Weidian product](https://okdata.online/apis/weidian/products/get/) | `weidian.get.product` | Product | $0.0025 per call |
| [Weidian product reviews](https://okdata.online/apis/weidian/products/reviews/list/) | `weidian.list.product_reviews` | Review[] | $0.045 per call · about 20 reviews per page |
| [Weidian shop](https://okdata.online/apis/weidian/shops/get/) | `weidian.get.shop` | Shop | $0.012 per call |
| [Weidian shop products](https://okdata.online/apis/weidian/shops/products/list/) | `weidian.list.shop_products` | Product[] | $0.022 per call · about 20 products per page |

## Good for

- Product research: `weidian.get.product`, `weidian.list.product_reviews`, `weidian.list.shop_products`
- Competitor monitoring: `weidian.get.product`, `weidian.get.shop`, `weidian.list.shop_products`
- Word of mouth: `weidian.list.product_reviews`
