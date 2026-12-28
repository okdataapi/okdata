# Ozon API

> One of Russia's biggest online marketplaces (ozon.ru): product search with prices in rubles, discounts, ratings and how many are left, and one product's prices with and without the Ozon Card, stock, specifications, variants, description, photos and the seller's rating and orders.

Canonical page: https://okdata.online/apis/ozon/

2 endpoints, $0.0035 to $0.035 per call. Region: Global. No Ozon login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Ozon product search](https://okdata.online/apis/ozon/products/search/) | `ozon.search.products` | Product[] | $0.035 per call · about 20 products per page |
| [Ozon product details](https://okdata.online/apis/ozon/products/get/) | `ozon.get.product` | Product | $0.0035 per call |

## Good for

- Product research: `ozon.search.products`, `ozon.get.product`
- Competitor monitoring: `ozon.search.products`, `ozon.get.product`
