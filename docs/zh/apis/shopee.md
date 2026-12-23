# Shopee 虾皮 API

> 东南亚、台湾和拉美的主流电商平台：商品搜索和详情、买家评价、店铺和热门搜索。

网页版：https://okdata.online/zh/apis/shopee/

3 个接口，每次 $0.0025 到 $0.075。地区：海外。不需要Shopee 虾皮账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Shopee 热门搜索](https://okdata.online/zh/apis/shopee/trends/list/) | `shopee.trends.list` | Trend[] | $0.0025/次 · 每页约 35 条榜单 |
| [Shopee 各规格评价数](https://okdata.online/zh/apis/shopee/products/reviews/variants/list/) | `shopee.list.review_counts_by_variant` | ReviewSummary[] | $0.075/次 · 每页约 200 条结果 |
| [Shopee 店铺分类](https://okdata.online/zh/apis/shopee/shops/categories/list/) | `shopee.list.shop_categories` | SearchFilter[] | $0.075/次 · 每页约 50 条结果 |

## 适合做什么

- 热点研究: `shopee.trends.list`
- 选品定价: `shopee.trends.list`, `shopee.list.review_counts_by_variant`, `shopee.list.shop_categories`
- 口碑分析: `shopee.list.review_counts_by_variant`
- 竞品监控: `shopee.list.shop_categories`
