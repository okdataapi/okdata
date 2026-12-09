# 京东 API

> 商品搜索、带规格的详情、详情图、查价和店铺商品。

网页版：https://okdata.online/zh/apis/jd/

5 个接口，每次 $0.043 到 $0.429。地区：中国大陆。不需要京东账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [京东商品搜索](https://okdata.online/zh/apis/jd/products/search/) | `jd.products.search` | Product[] | $0.043/次 · 每页约 48 个商品 |
| [京东商品详情](https://okdata.online/zh/apis/jd/products/get/) | `jd.products.get` | Product | $0.115/次 |
| [京东商品详情图](https://okdata.online/zh/apis/jd/products/description/get/) | `jd.products.description.get` | ProductMedia | $0.043/次 |
| [京东查价](https://okdata.online/zh/apis/jd/products/prices/get/) | `jd.products.prices.get` | Product[] | $0.429/次 · 每页约 1 个商品 |
| [京东店铺商品](https://okdata.online/zh/apis/jd/shops/products/list/) | `jd.shops.products.list` | Product[] | $0.058/次 · 每页约 24 个商品 |

## 适合做什么

- 选品定价: `jd.products.search`, `jd.products.get`, `jd.products.description.get`, `jd.products.prices.get`, `jd.shops.products.list`
- 竞品监控: `jd.products.search`, `jd.products.get`, `jd.products.prices.get`, `jd.shops.products.list`
