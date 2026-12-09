# 1688 API

> 批发货源：商品、阶梯价、供应商和采购商评价。

网页版：https://okdata.online/zh/apis/alibaba_1688/

14 个接口，每次 $0.029。地区：中国大陆。不需要1688账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [1688 商品搜索](https://okdata.online/zh/apis/alibaba_1688/products/search/) | `alibaba_1688.products.search` | Product[] | $0.029/次 · 每页约 20 个商品 |
| [1688 商品详情](https://okdata.online/zh/apis/alibaba_1688/products/get/) | `alibaba_1688.products.get` | Product | $0.029/次 |
| [1688 商品评价](https://okdata.online/zh/apis/alibaba_1688/products/reviews/list/) | `alibaba_1688.products.reviews.list` | Review[] | $0.029/次 · 每页约 10 条评价 |
| [1688 店铺商品](https://okdata.online/zh/apis/alibaba_1688/shops/products/list/) | `alibaba_1688.shops.products.list` | Product[] | $0.029/次 · 每页约 20 个商品 |
| [1688 以图搜货](https://okdata.online/zh/apis/alibaba_1688/products/search_by_image/) | `alibaba_1688.products.search_by_image` | Product[] | $0.029/次 · 每页约 20 个商品 |
| [1688 跨境商品搜索](https://okdata.online/zh/apis/alibaba_1688/cross_border/products/search/) | `alibaba_1688.cross_border.products.search` | Product[] | $0.029/次 · 每页约 20 个商品 |
| [1688 跨境以图搜货](https://okdata.online/zh/apis/alibaba_1688/cross_border/products/search_by_image/) | `alibaba_1688.cross_border.products.search_by_image` | Product[] | $0.029/次 · 每页约 20 个商品 |
| [1688 找工厂](https://okdata.online/zh/apis/alibaba_1688/factories/search/) | `alibaba_1688.factories.search` | Shop[] | $0.029/次 · 每页约 20 条结果 |
| [1688 类目](https://okdata.online/zh/apis/alibaba_1688/categories/list/) | `alibaba_1688.categories.list` | ProductCategory[] | $0.029/次 · 每页约 52 条结果 |
| [1688 类目商品](https://okdata.online/zh/apis/alibaba_1688/categories/products/list/) | `alibaba_1688.categories.products.list` | Product[] | $0.029/次 · 每页约 20 个商品 |
| [1688 供应商资料](https://okdata.online/zh/apis/alibaba_1688/shops/get/) | `alibaba_1688.shops.get` | Shop | $0.029/次 |
| [1688 店铺分类](https://okdata.online/zh/apis/alibaba_1688/shops/categories/list/) | `alibaba_1688.shops.categories.list` | ProductCategory[] | $0.029/次 · 每页约 10 条结果 |
| [1688 运费](https://okdata.online/zh/apis/alibaba_1688/products/shipping/get/) | `alibaba_1688.products.shipping.get` | ShippingQuote | $0.029/次 |
| [1688 商品详情图](https://okdata.online/zh/apis/alibaba_1688/products/detail_images/get/) | `alibaba_1688.products.detail_images.get` | ProductMedia | $0.029/次 |

## 适合做什么

- 选品定价: `alibaba_1688.products.search`, `alibaba_1688.products.get`, `alibaba_1688.products.reviews.list`, `alibaba_1688.shops.products.list`, `alibaba_1688.products.search_by_image`, `alibaba_1688.cross_border.products.search`, `alibaba_1688.cross_border.products.search_by_image`, `alibaba_1688.factories.search`, `alibaba_1688.categories.list`, `alibaba_1688.categories.products.list`, `alibaba_1688.shops.get`, `alibaba_1688.products.shipping.get`, `alibaba_1688.products.detail_images.get`
- 竞品监控: `alibaba_1688.products.search`, `alibaba_1688.shops.products.list`, `alibaba_1688.shops.get`, `alibaba_1688.shops.categories.list`
- 口碑分析: `alibaba_1688.products.reviews.list`
