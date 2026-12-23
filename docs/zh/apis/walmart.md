# Walmart 沃尔玛 API

> Walmart.com 商品：带价格、评分和库存的搜索，以及商品详情。

网页版：https://okdata.online/zh/apis/walmart/

6 个接口，每次 $0.0025 到 $0.12。地区：海外。不需要Walmart 沃尔玛账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Walmart 商品搜索](https://okdata.online/zh/apis/walmart/products/search/) | `walmart.products.search` | Product[] | $0.0035/次 · 每页约 20 个商品 |
| [Walmart 商品详情](https://okdata.online/zh/apis/walmart/products/get/) | `walmart.products.get` | Product | $0.0035/次 |
| [Walmart 类目](https://okdata.online/zh/apis/walmart/categories/list/) | `walmart.categories.list` | ProductCategory[] | $0.0025/次 · 每页约 40 条结果 |
| [Walmart 类目商品](https://okdata.online/zh/apis/walmart/categories/products/list/) | `walmart.categories.products.list` | Product[] | $0.0035/次 · 每页约 40 个商品 |
| [Walmart 畅销榜](https://okdata.online/zh/apis/walmart/products/bestsellers/list/) | `walmart.products.bestsellers.list` | Product[] | $0.0035/次 · 每页约 40 个商品 |
| [Walmart 商品卖家报价](https://okdata.online/zh/apis/walmart/products/offers/list/) | `walmart.list.product_offers` | Sku[] | $0.12/次 · 每页约 10 条结果 |

## 适合做什么

- 选品定价: `walmart.products.search`, `walmart.products.get`, `walmart.categories.list`, `walmart.categories.products.list`, `walmart.products.bestsellers.list`, `walmart.list.product_offers`
- 竞品监控: `walmart.products.search`, `walmart.categories.products.list`, `walmart.list.product_offers`
- 热点研究: `walmart.products.bestsellers.list`
