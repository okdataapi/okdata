# 速卖通 API

> 商品搜索和详情、买家评价和评分汇总，以及店铺评分，价格以美元计。

网页版：https://okdata.online/zh/apis/aliexpress/

5 个接口，每次 $0.0025 到 $0.022。地区：海外。不需要速卖通账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [速卖通商品搜索](https://okdata.online/zh/apis/aliexpress/products/search/) | `aliexpress.products.search` | Product[] | $0.022/次 · 每页约 20 个商品 |
| [速卖通商品详情](https://okdata.online/zh/apis/aliexpress/products/get/) | `aliexpress.products.get` | Product | $0.0035/次 |
| [速卖通商品评价](https://okdata.online/zh/apis/aliexpress/products/reviews/list/) | `aliexpress.products.reviews.list` | Review[] | $0.0025/次 · 每页约 20 条评价 |
| [速卖通商品评价概览](https://okdata.online/zh/apis/aliexpress/products/review_summary/get/) | `aliexpress.get.product_review_summary` | ReviewSummary | $0.0035/次 |
| [速卖通店铺评分](https://okdata.online/zh/apis/aliexpress/shops/get/) | `aliexpress.get.shop` | Shop | $0.0035/次 |

## 适合做什么

- 选品定价: `aliexpress.products.search`, `aliexpress.products.get`, `aliexpress.products.reviews.list`, `aliexpress.get.product_review_summary`
- 竞品监控: `aliexpress.products.search`, `aliexpress.get.shop`
- 口碑分析: `aliexpress.products.reviews.list`, `aliexpress.get.product_review_summary`
