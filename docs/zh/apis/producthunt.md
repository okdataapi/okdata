# Product Hunt API

> 科技新品的发布平台：当日、本周或本月的热门新品榜，以及周榜、月榜和年榜。

网页版：https://okdata.online/zh/apis/producthunt/

5 个接口，每次 $0.0035 到 $0.06。地区：海外。不需要Product Hunt账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Product Hunt 热门新品](https://okdata.online/zh/apis/producthunt/products/trending/) | `producthunt.products.trending` | Post[] | $0.0035/次 · 每页约 20 个商品 |
| [Product Hunt 产品详情](https://okdata.online/zh/apis/producthunt/products/get/) | `producthunt.products.get` | Post | $0.007/次 |
| [Product Hunt 产品评价](https://okdata.online/zh/apis/producthunt/products/reviews/list/) | `producthunt.products.reviews.list` | Review[] | $0.0035/次 · 每页约 20 条评价 |
| [Product Hunt 分类新品](https://okdata.online/zh/apis/producthunt/categories/products/list/) | `producthunt.list.category_products` | Post[] | $0.06/次 · 每页约 50 个商品 |
| [Product Hunt 周榜、月榜和年榜](https://okdata.online/zh/apis/producthunt/leaderboard/list/) | `producthunt.list.leaderboard` | Post[] | $0.06/次 · 每页约 50 条帖子 |

## 适合做什么

- 热点研究: `producthunt.products.trending`, `producthunt.list.category_products`, `producthunt.list.leaderboard`
- 选品定价: `producthunt.products.trending`, `producthunt.products.get`, `producthunt.list.category_products`, `producthunt.list.leaderboard`
- 竞品监控: `producthunt.products.get`, `producthunt.products.reviews.list`
- 口碑分析: `producthunt.products.reviews.list`
