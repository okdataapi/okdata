# Temu API

> Temu products: search with prices, discounts and units sold, and product details with options and specifications.

Canonical page: https://okdata.online/apis/temu/

2 endpoints, $0.0035 to $0.007 per call. Region: Global. No Temu login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Temu product search](https://okdata.online/apis/temu/products/search/) | `temu.products.search` | Product[] | $0.0035 per call · about 40 products per page |
| [Temu product details](https://okdata.online/apis/temu/products/get/) | `temu.products.get` | Product | $0.007 per call |

## Good for

- Product research: `temu.products.search`, `temu.products.get`
- Competitor monitoring: `temu.products.search`
