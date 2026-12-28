# Coupang 酷澎 API

> 韩国最大的电商平台，也在台湾经营：酷澎韩国站的类目商品、热销和降价榜，以及单个商品和它的价格走势；酷澎台湾站的商品搜索和类目畅销榜。

网页版：https://okdata.online/zh/apis/coupang/

6 个接口，每次 $0.0035 到 $0.06。地区：海外。不需要Coupang 酷澎账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Coupang 酷澎韩国类目商品](https://okdata.online/zh/apis/coupang/categories/products/list/) | `coupang.list.category_products` | Product[] | $0.06/次 · 每页约 32 个商品 |
| [Coupang 酷澎韩国热销和降价商品](https://okdata.online/zh/apis/coupang/products/popular/list/) | `coupang.list.popular_products` | Product[] | $0.06/次 · 每页约 32 个商品 |
| [Coupang 酷澎韩国商品和价格走势](https://okdata.online/zh/apis/coupang/products/get/) | `coupang.get.product` | Product | $0.005/次 |
| [Coupang 酷澎台湾商品搜索](https://okdata.online/zh/apis/coupang/products/search/) | `coupang.search.products` | Product[] | $0.06/次 · 每页约 25 个商品 |
| [Coupang 酷澎韩国商品搜索](https://okdata.online/zh/apis/coupang/products/search_korea/) | `coupang.search.korea_products` | Product[] | $0.0035/次 · 每页约 60 个商品 |
| [Coupang 酷澎台湾畅销榜](https://okdata.online/zh/apis/coupang/bestsellers/list/) | `coupang.list.bestsellers` | Product[] | $0.06/次 · 每页约 30 个商品 |

## 适合做什么

- 选品定价: `coupang.list.category_products`, `coupang.list.popular_products`, `coupang.get.product`, `coupang.search.products`, `coupang.search.korea_products`, `coupang.list.bestsellers`
- 竞品监控: `coupang.list.category_products`, `coupang.get.product`, `coupang.search.products`, `coupang.search.korea_products`
- 热点研究: `coupang.list.popular_products`, `coupang.list.bestsellers`
