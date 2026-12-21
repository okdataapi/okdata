# 京东 API

> 商品搜索、带规格的详情、详情图、查价和店铺商品。

网页版：https://okdata.online/zh/apis/jd/

7 个接口，每次 $0.007 到 $0.48。地区：中国大陆。不需要京东账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [京东商品搜索](https://okdata.online/zh/apis/jd/products/search/) | `jd.products.search` | Product[] | $0.06/次 · 每页约 48 个商品 |
| [京东商品详情](https://okdata.online/zh/apis/jd/products/get/) | `jd.products.get` | Product | $0.15/次 |
| [京东商品详情图](https://okdata.online/zh/apis/jd/products/description/get/) | `jd.products.description.get` | ProductMedia | $0.06/次 |
| [京东查价](https://okdata.online/zh/apis/jd/products/prices/get/) | `jd.products.prices.get` | Product[] | $0.48/次 · 每页约 1 个商品 |
| [京东店铺商品](https://okdata.online/zh/apis/jd/shops/products/list/) | `jd.shops.products.list` | Product[] | $0.075/次 · 每页约 24 个商品 |
| [京东热搜词](https://okdata.online/zh/apis/jd/trends/list/) | `jd.list.trends` | Trend[] | $0.007/次 · 每页约 14 条榜单 |
| [京东商品类目](https://okdata.online/zh/apis/jd/categories/list/) | `jd.list.categories` | ProductCategory[] | $0.007/次 · 每页约 233 条结果 |

## 适合做什么

- 选品定价: `jd.products.search`, `jd.products.get`, `jd.products.description.get`, `jd.products.prices.get`, `jd.shops.products.list`, `jd.list.trends`, `jd.list.categories`
- 竞品监控: `jd.products.search`, `jd.products.get`, `jd.products.prices.get`, `jd.shops.products.list`
- 热点研究: `jd.list.trends`
