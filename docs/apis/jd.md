# JD.com API

> Product search, details with variants, description images, prices and a shop's products.

Canonical page: https://okdata.online/apis/jd/

7 endpoints, $0.007 to $0.48 per call. Region: Mainland China. No JD.com login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [JD.com product search](https://okdata.online/apis/jd/products/search/) | `jd.products.search` | Product[] | $0.06 per call · about 48 products per page |
| [JD.com product details](https://okdata.online/apis/jd/products/get/) | `jd.products.get` | Product | $0.15 per call |
| [JD.com product description](https://okdata.online/apis/jd/products/description/get/) | `jd.products.description.get` | ProductMedia | $0.06 per call |
| [JD.com price](https://okdata.online/apis/jd/products/prices/get/) | `jd.products.prices.get` | Product[] | $0.48 per call · about 1 products per page |
| [JD.com shop products](https://okdata.online/apis/jd/shops/products/list/) | `jd.shops.products.list` | Product[] | $0.075 per call · about 24 products per page |
| [JD.com trending searches](https://okdata.online/apis/jd/trends/list/) | `jd.list.trends` | Trend[] | $0.007 per call · about 14 board entries per page |
| [JD.com categories](https://okdata.online/apis/jd/categories/list/) | `jd.list.categories` | ProductCategory[] | $0.007 per call · about 233 results per page |

## Good for

- Product research: `jd.products.search`, `jd.products.get`, `jd.products.description.get`, `jd.products.prices.get`, `jd.shops.products.list`, `jd.list.trends`, `jd.list.categories`
- Competitor monitoring: `jd.products.search`, `jd.products.get`, `jd.products.prices.get`, `jd.shops.products.list`
- Trend research: `jd.list.trends`
