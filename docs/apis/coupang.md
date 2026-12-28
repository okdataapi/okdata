# Coupang API

> Korea's biggest online store, also selling in Taiwan: Coupang Korea's category products, popular and price-drop lists and one product with its price history; Coupang Taiwan's product search and the best sellers of a category.

Canonical page: https://okdata.online/apis/coupang/

6 endpoints, $0.0035 to $0.06 per call. Region: Global. No Coupang login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Coupang Korea category products](https://okdata.online/apis/coupang/categories/products/list/) | `coupang.list.category_products` | Product[] | $0.06 per call · about 32 products per page |
| [Coupang Korea popular and price-drop products](https://okdata.online/apis/coupang/products/popular/list/) | `coupang.list.popular_products` | Product[] | $0.06 per call · about 32 products per page |
| [Coupang Korea product and price history](https://okdata.online/apis/coupang/products/get/) | `coupang.get.product` | Product | $0.005 per call |
| [Coupang Taiwan product search](https://okdata.online/apis/coupang/products/search/) | `coupang.search.products` | Product[] | $0.06 per call · about 25 products per page |
| [Coupang Korea product search](https://okdata.online/apis/coupang/products/search_korea/) | `coupang.search.korea_products` | Product[] | $0.0035 per call · about 60 products per page |
| [Coupang Taiwan best sellers](https://okdata.online/apis/coupang/bestsellers/list/) | `coupang.list.bestsellers` | Product[] | $0.06 per call · about 30 products per page |

## Good for

- Product research: `coupang.list.category_products`, `coupang.list.popular_products`, `coupang.get.product`, `coupang.search.products`, `coupang.search.korea_products`, `coupang.list.bestsellers`
- Competitor monitoring: `coupang.list.category_products`, `coupang.get.product`, `coupang.search.products`, `coupang.search.korea_products`
- Trend research: `coupang.list.popular_products`, `coupang.list.bestsellers`
