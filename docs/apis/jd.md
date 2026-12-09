# JD.com API

> Product search, details with variants, description images, prices and a shop's products.

Canonical page: https://okdata.online/apis/jd/

5 endpoints, $0.043 to $0.429 per call. Region: Mainland China. No JD.com login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [JD.com product search](https://okdata.online/apis/jd/products/search/) | `jd.products.search` | Product[] | $0.043 per call · about 48 products per page |
| [JD.com product details](https://okdata.online/apis/jd/products/get/) | `jd.products.get` | Product | $0.115 per call |
| [JD.com product description](https://okdata.online/apis/jd/products/description/get/) | `jd.products.description.get` | ProductMedia | $0.043 per call |
| [JD.com price](https://okdata.online/apis/jd/products/prices/get/) | `jd.products.prices.get` | Product[] | $0.429 per call · about 1 products per page |
| [JD.com shop products](https://okdata.online/apis/jd/shops/products/list/) | `jd.shops.products.list` | Product[] | $0.058 per call · about 24 products per page |

## Good for

- Product research: `jd.products.search`, `jd.products.get`, `jd.products.description.get`, `jd.products.prices.get`, `jd.shops.products.list`
- Competitor monitoring: `jd.products.search`, `jd.products.get`, `jd.products.prices.get`, `jd.shops.products.list`
