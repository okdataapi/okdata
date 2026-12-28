# Tokopedia API

> 印尼头部电商平台之一：商品搜索（含价格和销量）、商品详情、评价和评分分布、各规格的价格和库存、相关商品，店铺资料、评分、货架、在售商品和全店评价，店铺搜索、类目树和类目商品、今日促销和搜索联想词。

网页版：https://okdata.online/zh/apis/tokopedia/

16 个接口，每次 $0.0025 到 $0.022。地区：海外。不需要Tokopedia账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Tokopedia 商品搜索](https://okdata.online/zh/apis/tokopedia/products/search/) | `tokopedia.search.products` | Product[] | $0.022/次 · 每页约 20 个商品 |
| [Tokopedia 商品详情](https://okdata.online/zh/apis/tokopedia/products/get/) | `tokopedia.get.product` | Product | $0.0025/次 |
| [Tokopedia 商品评价](https://okdata.online/zh/apis/tokopedia/products/reviews/list/) | `tokopedia.list.product_reviews` | Review[] | $0.012/次 · 每页约 20 条评价 |
| [Tokopedia 商品评分分布](https://okdata.online/zh/apis/tokopedia/products/review_summary/get/) | `tokopedia.get.product_review_summary` | ReviewSummary | $0.007/次 |
| [Tokopedia 店铺资料](https://okdata.online/zh/apis/tokopedia/shops/get/) | `tokopedia.get.shop` | Shop | $0.0035/次 |
| [Tokopedia 店铺商品](https://okdata.online/zh/apis/tokopedia/shops/products/list/) | `tokopedia.list.shop_products` | Product[] | $0.022/次 · 每页约 20 个商品 |
| [Tokopedia 店铺评分](https://okdata.online/zh/apis/tokopedia/shops/ratings/get/) | `tokopedia.get.shop_ratings` | Shop | $0.0035/次 |
| [Tokopedia 店铺货架](https://okdata.online/zh/apis/tokopedia/shops/showcases/list/) | `tokopedia.list.shop_showcases` | ProductCategory[] | $0.007/次 · 每页约 40 条结果 |
| [Tokopedia 类目](https://okdata.online/zh/apis/tokopedia/categories/list/) | `tokopedia.list.categories` | ProductCategory[] | $0.007/次 · 每页约 30 条结果 |
| [Tokopedia 今日促销](https://okdata.online/zh/apis/tokopedia/deals/list/) | `tokopedia.list.deals` | Product[] | $0.012/次 · 每页约 20 个商品 |
| [Tokopedia 类目商品](https://okdata.online/zh/apis/tokopedia/categories/products/list/) | `tokopedia.list.category_products` | Product[] | $0.012/次 · 每页约 20 个商品 |
| [Tokopedia 相关商品](https://okdata.online/zh/apis/tokopedia/products/related/) | `tokopedia.related.products` | Product[] | $0.007/次 · 每页约 12 个商品 |
| [Tokopedia 商品规格](https://okdata.online/zh/apis/tokopedia/products/skus/list/) | `tokopedia.list.product_skus` | Sku[] | $0.0025/次 · 每页约 10 条结果 |
| [Tokopedia 店铺商品评价](https://okdata.online/zh/apis/tokopedia/shops/reviews/list/) | `tokopedia.list.shop_reviews` | Review[] | $0.009/次 · 每页约 20 条评价 |
| [Tokopedia 店铺搜索](https://okdata.online/zh/apis/tokopedia/shops/search/) | `tokopedia.search.shops` | Shop[] | $0.005/次 · 每页约 10 条结果 |
| [Tokopedia 搜索联想词](https://okdata.online/zh/apis/tokopedia/suggestions/list/) | `tokopedia.list.search_suggestions` | Trend[] | $0.007/次 · 每页约 10 条榜单 |

## 适合做什么

- 选品定价: `tokopedia.search.products`, `tokopedia.get.product`, `tokopedia.list.product_reviews`, `tokopedia.get.product_review_summary`, `tokopedia.list.shop_products`, `tokopedia.list.categories`, `tokopedia.list.deals`, `tokopedia.list.category_products`, `tokopedia.related.products`, `tokopedia.list.product_skus`, `tokopedia.search.shops`, `tokopedia.list.search_suggestions`
- 竞品监控: `tokopedia.search.products`, `tokopedia.get.shop`, `tokopedia.list.shop_products`, `tokopedia.get.shop_ratings`, `tokopedia.list.shop_showcases`, `tokopedia.list.deals`, `tokopedia.list.category_products`, `tokopedia.related.products`, `tokopedia.list.product_skus`, `tokopedia.list.shop_reviews`, `tokopedia.search.shops`
- 口碑分析: `tokopedia.list.product_reviews`, `tokopedia.get.product_review_summary`, `tokopedia.get.shop_ratings`, `tokopedia.list.shop_reviews`
- 热点研究: `tokopedia.list.search_suggestions`
