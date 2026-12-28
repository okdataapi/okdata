# 京东 API

> 商品搜索、带规格的详情、详情图、查价、买家评价、店铺商品和搜索联想词。

网页版：https://okdata.online/zh/apis/jd/

13 个接口，每次 $0.005 到 $0.48。地区：中国大陆。不需要京东账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [京东商品搜索](https://okdata.online/zh/apis/jd/products/search/) | `jd.products.search` | Product[] | $0.06/次 · 每页约 48 个商品 |
| [京东商品详情](https://okdata.online/zh/apis/jd/products/get/) | `jd.products.get` | Product | $0.15/次 |
| [京东商品详情图](https://okdata.online/zh/apis/jd/products/description/get/) | `jd.products.description.get` | ProductMedia | $0.06/次 |
| [京东查价](https://okdata.online/zh/apis/jd/products/prices/get/) | `jd.products.prices.get` | Product[] | $0.48/次 · 每页约 1 个商品 |
| [京东店铺商品](https://okdata.online/zh/apis/jd/shops/products/list/) | `jd.shops.products.list` | Product[] | $0.075/次 · 每页约 24 个商品 |
| [京东热搜词](https://okdata.online/zh/apis/jd/trends/list/) | `jd.list.trends` | Trend[] | $0.007/次 · 每页约 14 条榜单 |
| [京东商品类目](https://okdata.online/zh/apis/jd/categories/list/) | `jd.list.categories` | ProductCategory[] | $0.007/次 · 每页约 233 条结果 |
| [京东店铺信息](https://okdata.online/zh/apis/jd/shops/get/) | `jd.get.shop` | Shop | $0.005/次 |
| [京东商品问答](https://okdata.online/zh/apis/jd/products/questions/list/) | `jd.list.product_questions` | Comment[] | $0.005/次 · 每页约 10 条评论 |
| [京东问题的全部回答](https://okdata.online/zh/apis/jd/questions/answers/list/) | `jd.list.question_answers` | Comment[] | $0.005/次 · 每页约 10 条评论 |
| [京东商品评价概览](https://okdata.online/zh/apis/jd/products/review_summary/get/) | `jd.get.product_review_summary` | ReviewSummary | $0.035/次 |
| [京东搜索联想词](https://okdata.online/zh/apis/jd/suggestions/list/) | `jd.list.search_suggestions` | Trend[] | $0.007/次 · 每页约 13 条榜单 |
| [京东商品评价](https://okdata.online/zh/apis/jd/products/reviews/list/) | `jd.list.product_reviews` | Review[] | $0.035/次 · 每页约 10 条评价 |

## 适合做什么

- 选品定价: `jd.products.search`, `jd.products.get`, `jd.products.description.get`, `jd.products.prices.get`, `jd.shops.products.list`, `jd.list.trends`, `jd.list.categories`, `jd.get.shop`, `jd.list.product_questions`, `jd.list.question_answers`, `jd.get.product_review_summary`, `jd.list.search_suggestions`, `jd.list.product_reviews`
- 竞品监控: `jd.products.search`, `jd.products.get`, `jd.products.prices.get`, `jd.shops.products.list`, `jd.get.shop`
- 热点研究: `jd.list.trends`, `jd.list.search_suggestions`
- 口碑分析: `jd.list.product_questions`, `jd.list.question_answers`, `jd.get.product_review_summary`, `jd.list.product_reviews`
