# Product Hunt API

> 科技新品的发布平台：当日、本周或本月的热门新品榜。

网页版：https://okdata.online/zh/apis/producthunt/

3 个接口，每次 $0.003 到 $0.006。地区：海外。不需要Product Hunt账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Product Hunt 热门新品](https://okdata.online/zh/apis/producthunt/products/trending/) | `producthunt.products.trending` | Post[] | $0.003/次 · 每页约 20 个商品 |
| [Product Hunt 产品详情](https://okdata.online/zh/apis/producthunt/products/get/) | `producthunt.products.get` | Post | $0.006/次 |
| [Product Hunt 产品评价](https://okdata.online/zh/apis/producthunt/products/reviews/list/) | `producthunt.products.reviews.list` | Review[] | $0.003/次 · 每页约 20 条评价 |

## 适合做什么

- 热点研究: `producthunt.products.trending`
- 选品定价: `producthunt.products.trending`, `producthunt.products.get`
- 竞品监控: `producthunt.products.get`, `producthunt.products.reviews.list`
- 口碑分析: `producthunt.products.reviews.list`
