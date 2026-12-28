# Dewu (得物, POIZON) API

> China's marketplace for authenticated sneakers, streetwear and luxury: a product's lowest price, price range across sizes, retail price, style number and sizes, and from its international site (POIZON) product search and every size's price in Korean won.

Canonical page: https://okdata.online/apis/dewu/

3 endpoints, $0.0025 to $0.022 per call. Region: Mainland China. No Dewu (得物, POIZON) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Dewu product price summary](https://okdata.online/apis/dewu/products/get/) | `dewu.get.product` | Product | $0.012 per call |
| [Dewu product search](https://okdata.online/apis/dewu/products/search/) | `dewu.search.products` | Product[] | $0.022 per call · about 20 products per page |
| [Dewu product details and size prices](https://okdata.online/apis/dewu/products/sizes/get/) | `dewu.get.product_sizes` | Product | $0.0025 per call |

## Good for

- Product research: `dewu.get.product`, `dewu.search.products`, `dewu.get.product_sizes`
- Competitor monitoring: `dewu.get.product`, `dewu.search.products`, `dewu.get.product_sizes`
