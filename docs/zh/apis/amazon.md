# 亚马逊 API

> 22 个国家站点的商品搜索、详情、评论和畅销榜，评分汇总，18 个站点的今日特价，以及 amazon.com 的卖家资料和搜索联想词。

网页版：https://okdata.online/zh/apis/amazon/

18 个接口，每次 $0.0025 到 $0.60。地区：海外。不需要亚马逊账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [亚马逊商品搜索](https://okdata.online/zh/apis/amazon/products/search/) | `amazon.products.search` | Product[] | $0.022/次 · 每页约 48 个商品 |
| [亚马逊商品详情](https://okdata.online/zh/apis/amazon/products/get/) | `amazon.products.get` | Product | $0.022/次 |
| [亚马逊商品评论](https://okdata.online/zh/apis/amazon/products/reviews/list/) | `amazon.products.reviews.list` | Review[] | $0.022/次 · 每页约 10 条评价 |
| [亚马逊畅销榜](https://okdata.online/zh/apis/amazon/bestsellers/list/) | `amazon.bestsellers.list` | Product[] | $0.022/次 · 每页约 50 个商品 |
| [亚马逊类目商品](https://okdata.online/zh/apis/amazon/categories/products/list/) | `amazon.categories.products.list` | Product[] | $0.035/次 · 每页约 48 个商品 |
| [Amazon 商品卖家报价](https://okdata.online/zh/apis/amazon/products/offers/list/) | `amazon.products.offers.list` | Sku[] | $0.016/次 · 每页约 10 条结果 |
| [Amazon 卖家在售商品](https://okdata.online/zh/apis/amazon/sellers/products/list/) | `amazon.sellers.products.list` | Product[] | $0.022/次 · 每页约 16 个商品 |
| [Amazon 商品库存](https://okdata.online/zh/apis/amazon/products/stock/get/) | `amazon.products.stock.get` | Sku | $0.016/次 |
| [Amazon 关键词搜索量](https://okdata.online/zh/apis/amazon/keywords/volume/list/) | `amazon.keywords.volume.list` | KeywordRelated[] | $0.028/次 · 每页约 20 条结果 |
| [亚马逊商品排名关键词](https://okdata.online/zh/apis/amazon/products/keywords/list/) | `amazon.list.ranked_keywords` | KeywordRank[] | $0.60/次 · 每页约 20 条结果 |
| [亚马逊多个商品的共同关键词](https://okdata.online/zh/apis/amazon/keywords/intersections/list/) | `amazon.list.keyword_intersections` | KeywordRank[] | $0.028/次 · 每页约 100 条结果 |
| [亚马逊卖家反馈](https://okdata.online/zh/apis/amazon/sellers/reviews/list/) | `amazon.list.seller_reviews` | Review[] | $0.0035/次 · 每页约 5 条评价 |
| [亚马逊达人店铺](https://okdata.online/zh/apis/amazon/creators/storefront/get/) | `amazon.get.creator_storefront` | Shop | $0.005/次 |
| [亚马逊今日特价](https://okdata.online/zh/apis/amazon/deals/list/) | `amazon.list.deals` | Product[] | $0.0025/次 · 每页约 30 个商品 |
| [亚马逊搜索联想词](https://okdata.online/zh/apis/amazon/suggestions/list/) | `amazon.list.search_suggestions` | Trend[] | $0.0025/次 · 每页约 10 条榜单 |
| [亚马逊畅销榜类目](https://okdata.online/zh/apis/amazon/bestsellers/categories/list/) | `amazon.list.bestseller_categories` | ProductCategory[] | $0.0025/次 · 每页约 40 条结果 |
| [亚马逊商品评价概览](https://okdata.online/zh/apis/amazon/products/review_summary/get/) | `amazon.get.product_review_summary` | ReviewSummary | $0.035/次 |
| [亚马逊卖家资料](https://okdata.online/zh/apis/amazon/sellers/get/) | `amazon.get.seller` | Shop | $0.0025/次 |

## 适合做什么

- 选品定价: `amazon.products.search`, `amazon.products.get`, `amazon.products.reviews.list`, `amazon.bestsellers.list`, `amazon.categories.products.list`, `amazon.products.offers.list`, `amazon.sellers.products.list`, `amazon.products.stock.get`, `amazon.keywords.volume.list`, `amazon.list.ranked_keywords`, `amazon.list.keyword_intersections`, `amazon.get.creator_storefront`, `amazon.list.deals`, `amazon.list.search_suggestions`, `amazon.list.bestseller_categories`, `amazon.get.product_review_summary`
- 竞品监控: `amazon.products.search`, `amazon.products.get`, `amazon.products.offers.list`, `amazon.sellers.products.list`, `amazon.products.stock.get`, `amazon.list.ranked_keywords`, `amazon.list.keyword_intersections`, `amazon.list.seller_reviews`, `amazon.list.deals`, `amazon.get.seller`
- 口碑分析: `amazon.products.reviews.list`, `amazon.list.seller_reviews`, `amazon.get.product_review_summary`
- 热点研究: `amazon.bestsellers.list`, `amazon.categories.products.list`, `amazon.keywords.volume.list`, `amazon.list.search_suggestions`
- 找博主: `amazon.get.creator_storefront`
