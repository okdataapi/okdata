# Shopee 虾皮 API

> 东南亚、台湾和拉美的主流电商平台：商品搜索和详情、买家评价、店铺和热门搜索。

网页版：https://okdata.online/zh/apis/shopee/

6 个接口，每次 $0.0012 到 $0.027。地区：海外。不需要Shopee 虾皮账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Shopee 商品搜索](https://okdata.online/zh/apis/shopee/products/search/) | `shopee.products.search` | Product[] | $0.013/次 · 每页约 20 个商品 |
| [Shopee 商品详情](https://okdata.online/zh/apis/shopee/products/get/) | `shopee.products.get` | Product | $0.003/次 |
| [Shopee 商品评价](https://okdata.online/zh/apis/shopee/products/reviews/list/) | `shopee.products.reviews.list` | Review[] | $0.027/次 · 每页约 20 条评价 |
| [Shopee 店铺资料](https://okdata.online/zh/apis/shopee/shops/get/) | `shopee.shops.get` | Shop | $0.0012/次 |
| [Shopee 店铺商品](https://okdata.online/zh/apis/shopee/shops/products/list/) | `shopee.shops.products.list` | Product[] | $0.003/次 · 每页约 20 个商品 |
| [Shopee 热门搜索](https://okdata.online/zh/apis/shopee/trends/list/) | `shopee.trends.list` | Trend[] | $0.0012/次 · 每页约 35 条榜单 |

## 适合做什么

- 选品定价: `shopee.products.search`, `shopee.products.get`, `shopee.products.reviews.list`, `shopee.shops.products.list`, `shopee.trends.list`
- 竞品监控: `shopee.products.search`, `shopee.products.get`, `shopee.shops.get`, `shopee.shops.products.list`
- 口碑分析: `shopee.products.reviews.list`
- 热点研究: `shopee.trends.list`
