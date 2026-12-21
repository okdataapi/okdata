# Etsy API

> 手工和复古商品：商品搜索、商品详情、店铺资料和店铺的买家评价。

网页版：https://okdata.online/zh/apis/etsy/

4 个接口，每次 $0.0035。地区：海外。不需要Etsy账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Etsy 商品搜索](https://okdata.online/zh/apis/etsy/products/search/) | `etsy.products.search` | Product[] | $0.0035/次 · 每页约 20 个商品 |
| [Etsy 商品详情](https://okdata.online/zh/apis/etsy/products/get/) | `etsy.products.get` | Product | $0.0035/次 |
| [Etsy 店铺资料](https://okdata.online/zh/apis/etsy/shops/get/) | `etsy.shops.get` | Shop | $0.0035/次 |
| [Etsy 店铺评价](https://okdata.online/zh/apis/etsy/shops/reviews/list/) | `etsy.shops.reviews.list` | Review[] | $0.0035/次 · 每页约 20 条评价 |

## 适合做什么

- 选品定价: `etsy.products.search`, `etsy.products.get`
- 竞品监控: `etsy.products.search`, `etsy.shops.get`, `etsy.shops.reviews.list`
- 口碑分析: `etsy.shops.reviews.list`
