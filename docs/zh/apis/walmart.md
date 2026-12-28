# Walmart 沃尔玛 API

> Walmart.com 商品：带价格、评分和库存的搜索，商品详情和评分汇总，类目畅销榜、搜索联想词，以及第三方卖家和它们的商品。

网页版：https://okdata.online/zh/apis/walmart/

10 个接口，每次 $0.0025 到 $0.12。地区：海外。不需要Walmart 沃尔玛账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Walmart 商品搜索](https://okdata.online/zh/apis/walmart/products/search/) | `walmart.products.search` | Product[] | $0.0035/次 · 每页约 20 个商品 |
| [Walmart 商品详情](https://okdata.online/zh/apis/walmart/products/get/) | `walmart.products.get` | Product | $0.0035/次 |
| [Walmart 类目](https://okdata.online/zh/apis/walmart/categories/list/) | `walmart.categories.list` | ProductCategory[] | $0.0025/次 · 每页约 40 条结果 |
| [Walmart 类目商品](https://okdata.online/zh/apis/walmart/categories/products/list/) | `walmart.categories.products.list` | Product[] | $0.0035/次 · 每页约 40 个商品 |
| [Walmart 畅销榜](https://okdata.online/zh/apis/walmart/products/bestsellers/list/) | `walmart.products.bestsellers.list` | Product[] | $0.0035/次 · 每页约 40 个商品 |
| [Walmart 商品卖家报价](https://okdata.online/zh/apis/walmart/products/offers/list/) | `walmart.list.product_offers` | Sku[] | $0.12/次 · 每页约 10 条结果 |
| [Walmart 搜索联想词](https://okdata.online/zh/apis/walmart/suggestions/list/) | `walmart.list.search_suggestions` | Trend[] | $0.0025/次 · 每页约 10 条榜单 |
| [Walmart 商品评价概览](https://okdata.online/zh/apis/walmart/products/review_summary/get/) | `walmart.get.product_review_summary` | ReviewSummary | $0.0035/次 |
| [Walmart 卖家资料](https://okdata.online/zh/apis/walmart/sellers/get/) | `walmart.get.seller` | Shop | $0.005/次 |
| [Walmart 卖家在售商品](https://okdata.online/zh/apis/walmart/sellers/products/list/) | `walmart.list.seller_products` | Product[] | $0.0035/次 · 每页约 40 个商品 |

## 适合做什么

- 选品定价: `walmart.products.search`, `walmart.products.get`, `walmart.categories.list`, `walmart.categories.products.list`, `walmart.products.bestsellers.list`, `walmart.list.product_offers`, `walmart.list.search_suggestions`, `walmart.get.product_review_summary`, `walmart.list.seller_products`
- 竞品监控: `walmart.products.search`, `walmart.categories.products.list`, `walmart.list.product_offers`, `walmart.get.seller`, `walmart.list.seller_products`
- 热点研究: `walmart.products.bestsellers.list`, `walmart.list.search_suggestions`
- 口碑分析: `walmart.get.product_review_summary`
