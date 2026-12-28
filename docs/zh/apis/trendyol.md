# Trendyol API

> 土耳其最大的电商平台：商品搜索、商品详情及各卖家报价、评价、买了又买、搜索词的筛选项、店铺资料、在售商品及全店评价、类目或品牌的畅销商品、类目榜前 100、类目树、商品每日价格、商品问答和相似商品、店铺服务评分，以及热搜词。

网页版：https://okdata.online/zh/apis/trendyol/

17 个接口，每次 $0.0025 到 $0.035。地区：海外。不需要Trendyol账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Trendyol 商品搜索](https://okdata.online/zh/apis/trendyol/products/search/) | `trendyol.search.products` | Product[] | $0.022/次 · 每页约 36 个商品 |
| [Trendyol 商品详情](https://okdata.online/zh/apis/trendyol/products/get/) | `trendyol.get.product` | Product | $0.0025/次 |
| [Trendyol 商品各卖家报价](https://okdata.online/zh/apis/trendyol/products/offers/list/) | `trendyol.list.product_offers` | Product[] | $0.0025/次 · 每页约 30 个商品 |
| [Trendyol 商品评价](https://okdata.online/zh/apis/trendyol/products/reviews/list/) | `trendyol.list.product_reviews` | Review[] | $0.022/次 · 每页约 30 条评价 |
| [Trendyol 搜索筛选项](https://okdata.online/zh/apis/trendyol/filters/list/) | `trendyol.list.search_filters` | SearchFilter[] | $0.007/次 · 每页约 200 条结果 |
| [Trendyol 店铺资料](https://okdata.online/zh/apis/trendyol/shops/get/) | `trendyol.get.shop` | Shop | $0.009/次 |
| [Trendyol 店铺商品](https://okdata.online/zh/apis/trendyol/shops/products/list/) | `trendyol.list.shop_products` | Product[] | $0.022/次 · 每页约 36 个商品 |
| [Trendyol 类目和品牌商品](https://okdata.online/zh/apis/trendyol/categories/products/list/) | `trendyol.list.category_products` | Product[] | $0.022/次 · 每页约 36 个商品 |
| [Trendyol 热搜词](https://okdata.online/zh/apis/trendyol/keywords/trending/) | `trendyol.trending.keywords` | Trend[] | $0.007/次 · 每页约 10 条榜单 |
| [Trendyol 买了又买](https://okdata.online/zh/apis/trendyol/products/bought_together/list/) | `trendyol.list.bought_together` | Product[] | $0.009/次 · 每页约 20 个商品 |
| [Trendyol 类目榜前 100](https://okdata.online/zh/apis/trendyol/categories/rankings/list/) | `trendyol.list.category_rankings` | Product[] | $0.009/次 · 每页约 20 个商品 |
| [Trendyol 店铺商品评价](https://okdata.online/zh/apis/trendyol/shops/product_reviews/list/) | `trendyol.list.shop_product_reviews` | Review[] | $0.007/次 · 每页约 20 条评价 |
| [Trendyol 类目](https://okdata.online/zh/apis/trendyol/categories/list/) | `trendyol.list.categories` | ProductCategory[] | $0.007/次 · 每页约 19 条结果 |
| [Trendyol 每日价格走势](https://okdata.online/zh/apis/trendyol/products/prices/history/) | `trendyol.history.product_prices` | PriceQuote | $0.035/次 |
| [Trendyol 商品问答](https://okdata.online/zh/apis/trendyol/products/questions/list/) | `trendyol.list.product_questions` | Question[] | $0.012/次 · 每页约 20 条结果 |
| [Trendyol 相似商品](https://okdata.online/zh/apis/trendyol/products/related/) | `trendyol.related.products` | Product[] | $0.009/次 · 每页约 20 个商品 |
| [Trendyol 店铺服务评价](https://okdata.online/zh/apis/trendyol/shops/reviews/list/) | `trendyol.list.shop_reviews` | Review[] | $0.007/次 · 每页约 20 条评价 |

## 适合做什么

- 选品定价: `trendyol.search.products`, `trendyol.get.product`, `trendyol.list.product_offers`, `trendyol.list.product_reviews`, `trendyol.list.search_filters`, `trendyol.list.shop_products`, `trendyol.list.category_products`, `trendyol.trending.keywords`, `trendyol.list.bought_together`, `trendyol.list.category_rankings`, `trendyol.list.categories`, `trendyol.history.product_prices`, `trendyol.list.product_questions`, `trendyol.related.products`
- 竞品监控: `trendyol.search.products`, `trendyol.list.product_offers`, `trendyol.list.search_filters`, `trendyol.get.shop`, `trendyol.list.shop_products`, `trendyol.list.category_products`, `trendyol.list.bought_together`, `trendyol.list.shop_product_reviews`, `trendyol.history.product_prices`, `trendyol.related.products`, `trendyol.list.shop_reviews`
- 口碑分析: `trendyol.list.product_reviews`, `trendyol.list.shop_product_reviews`, `trendyol.list.product_questions`, `trendyol.list.shop_reviews`
- 热点研究: `trendyol.trending.keywords`, `trendyol.list.category_rankings`
