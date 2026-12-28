# Shopee 虾皮 API

> 东南亚、台湾和拉美的主流电商平台：商品搜索和详情、买家评价、店铺和官方店目录、限时抢购、热门搜索和搜索联想词。

网页版：https://okdata.online/zh/apis/shopee/

11 个接口，每次 $0.0025 到 $0.075。地区：海外。不需要Shopee 虾皮账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Shopee 商品搜索](https://okdata.online/zh/apis/shopee/products/search/) | `shopee.products.search` | Product[] | $0.016/次 · 每页约 20 个商品 |
| [Shopee 商品详情](https://okdata.online/zh/apis/shopee/products/get/) | `shopee.products.get` | Product | $0.0035/次 |
| [Shopee 商品评价](https://okdata.online/zh/apis/shopee/products/reviews/list/) | `shopee.products.reviews.list` | Review[] | $0.035/次 · 每页约 20 条评价 |
| [Shopee 店铺资料](https://okdata.online/zh/apis/shopee/shops/get/) | `shopee.shops.get` | Shop | $0.0025/次 |
| [Shopee 店铺商品](https://okdata.online/zh/apis/shopee/shops/products/list/) | `shopee.shops.products.list` | Product[] | $0.0035/次 · 每页约 20 个商品 |
| [Shopee 热门搜索](https://okdata.online/zh/apis/shopee/trends/list/) | `shopee.trends.list` | Trend[] | $0.0025/次 · 每页约 35 条榜单 |
| [Shopee 各规格评价数](https://okdata.online/zh/apis/shopee/products/reviews/variants/list/) | `shopee.list.review_counts_by_variant` | ReviewSummary[] | $0.075/次 · 每页约 200 条结果 |
| [Shopee 店铺分类](https://okdata.online/zh/apis/shopee/shops/categories/list/) | `shopee.list.shop_categories` | SearchFilter[] | $0.075/次 · 每页约 50 条结果 |
| [Shopee 搜索联想词](https://okdata.online/zh/apis/shopee/suggestions/list/) | `shopee.list.search_suggestions` | Trend[] | $0.0025/次 · 每页约 10 条榜单 |
| [Shopee 限时抢购](https://okdata.online/zh/apis/shopee/flash_sales/list/) | `shopee.list.flash_sales` | Product[] | $0.035/次 · 每页约 16 个商品 |
| [Shopee 官方店名录（Shopee Mall）](https://okdata.online/zh/apis/shopee/shops/official/list/) | `shopee.list.official_shops` | Shop[] | $0.06/次 · 每页约 100 条结果 |

## 适合做什么

- 选品定价: `shopee.products.search`, `shopee.products.get`, `shopee.products.reviews.list`, `shopee.shops.products.list`, `shopee.trends.list`, `shopee.list.review_counts_by_variant`, `shopee.list.shop_categories`, `shopee.list.search_suggestions`, `shopee.list.flash_sales`
- 竞品监控: `shopee.products.search`, `shopee.products.get`, `shopee.shops.get`, `shopee.shops.products.list`, `shopee.list.shop_categories`, `shopee.list.flash_sales`, `shopee.list.official_shops`
- 口碑分析: `shopee.products.reviews.list`, `shopee.list.review_counts_by_variant`
- 热点研究: `shopee.trends.list`, `shopee.list.search_suggestions`
