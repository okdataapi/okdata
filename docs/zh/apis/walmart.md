# Walmart 沃尔玛 API

> Walmart.com 商品：带价格、评分和库存的搜索，以及商品详情。

网页版：https://okdata.online/zh/apis/walmart/

3 个接口，每次 $0.003。地区：海外。不需要Walmart 沃尔玛账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Walmart 商品搜索](https://okdata.online/zh/apis/walmart/products/search/) | `walmart.products.search` | Product[] | $0.003/次 · 每页约 20 个商品 |
| [Walmart 商品详情](https://okdata.online/zh/apis/walmart/products/get/) | `walmart.products.get` | Product | $0.003/次 |
| [Walmart 商品评论](https://okdata.online/zh/apis/walmart/products/reviews/list/) | `walmart.products.reviews.list` | Review[] | $0.003/次 · 每页约 40 条评价 |

## 适合做什么

- 选品定价: `walmart.products.search`, `walmart.products.get`, `walmart.products.reviews.list`
- 竞品监控: `walmart.products.search`
- 口碑分析: `walmart.products.reviews.list`
