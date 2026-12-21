# Etsy API

> Handmade and vintage listings: search, listing details, shops and buyers' reviews of a shop.

Canonical page: https://okdata.online/apis/etsy/

4 endpoints, $0.0035 per call. Region: Global. No Etsy login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Etsy listing search](https://okdata.online/apis/etsy/products/search/) | `etsy.products.search` | Product[] | $0.0035 per call · about 20 products per page |
| [Etsy listing details](https://okdata.online/apis/etsy/products/get/) | `etsy.products.get` | Product | $0.0035 per call |
| [Etsy shop profile](https://okdata.online/apis/etsy/shops/get/) | `etsy.shops.get` | Shop | $0.0035 per call |
| [Etsy shop reviews](https://okdata.online/apis/etsy/shops/reviews/list/) | `etsy.shops.reviews.list` | Review[] | $0.0035 per call · about 20 reviews per page |

## Good for

- Product research: `etsy.products.search`, `etsy.products.get`
- Competitor monitoring: `etsy.products.search`, `etsy.shops.get`, `etsy.shops.reviews.list`
- Word of mouth: `etsy.shops.reviews.list`
