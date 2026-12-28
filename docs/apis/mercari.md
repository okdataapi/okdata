# Mercari API

> Mercari US (mercari.com), the US second-hand marketplace: item search with prices, condition and status, sold items at the prices their pages show, and one item's description, photos, shipping, likes and the seller's rating and sales.

Canonical page: https://okdata.online/apis/mercari/

2 endpoints, $0.0025 to $0.028 per call. Region: Global. No Mercari login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Mercari US item search](https://okdata.online/apis/mercari/products/search/) | `mercari.search.products` | Product[] | $0.028 per call · about 20 products per page |
| [Mercari US item details](https://okdata.online/apis/mercari/products/get/) | `mercari.get.product` | Product | $0.0025 per call |

## Good for

- Product research: `mercari.search.products`, `mercari.get.product`
- Competitor monitoring: `mercari.search.products`
