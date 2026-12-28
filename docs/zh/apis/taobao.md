# 淘宝天猫 API

> 商品搜索、带 SKU 的详情、买家评价、店铺商品、类目商品和热搜词。

网页版：https://okdata.online/zh/apis/taobao/

10 个接口，每次 $0.007 到 $0.095。地区：中国大陆。不需要淘宝天猫账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [淘宝商品搜索](https://okdata.online/zh/apis/taobao/products/search/) | `taobao.products.search` | Product[] | $0.075/次 · 每页约 10 个商品 |
| [淘宝商品详情](https://okdata.online/zh/apis/taobao/products/get/) | `taobao.products.get` | Product | $0.06/次 |
| [淘宝商品评价](https://okdata.online/zh/apis/taobao/products/reviews/list/) | `taobao.products.reviews.list` | Review[] | $0.075/次 · 每页约 20 条评价 |
| [淘宝店铺商品](https://okdata.online/zh/apis/taobao/shops/products/list/) | `taobao.shops.products.list` | Product[] | $0.075/次 · 每页约 60 个商品 |
| [淘宝店铺信息](https://okdata.online/zh/apis/taobao/shops/get/) | `taobao.shops.get` | Shop | $0.095/次 |
| [淘宝商品问大家](https://okdata.online/zh/apis/taobao/products/questions/list/) | `taobao.products.questions.list` | Question[] | $0.06/次 · 每页约 10 条结果 |
| [淘宝商品详情图](https://okdata.online/zh/apis/taobao/products/detail_images/get/) | `taobao.products.detail_images.get` | ProductMedia | $0.035/次 |
| [淘宝商品销量](https://okdata.online/zh/apis/taobao/products/sales/get/) | `taobao.products.sales.get` | ProductSales | $0.06/次 |
| [淘宝热搜词](https://okdata.online/zh/apis/taobao/trends/list/) | `taobao.list.trends` | Trend[] | $0.007/次 · 每页约 10 条榜单 |
| [淘宝类目商品](https://okdata.online/zh/apis/taobao/categories/products/list/) | `taobao.list.category_products` | Product[] | $0.045/次 · 每页约 20 个商品 |

## 适合做什么

- 选品定价: `taobao.products.search`, `taobao.products.get`, `taobao.products.reviews.list`, `taobao.shops.products.list`, `taobao.products.questions.list`, `taobao.products.detail_images.get`, `taobao.products.sales.get`, `taobao.list.trends`, `taobao.list.category_products`
- 竞品监控: `taobao.products.search`, `taobao.products.get`, `taobao.shops.products.list`, `taobao.shops.get`, `taobao.list.category_products`
- 口碑分析: `taobao.products.reviews.list`, `taobao.products.questions.list`
- 热点研究: `taobao.list.trends`
