# Mercari 美国站 API

> Mercari 美国站（mercari.com），美国的二手交易平台：按关键词搜商品（价格、成色、在售或已售），查已售出商品页面上的价格，以及单件商品的描述、图片、运费、点赞数和卖家的评分与卖出件数。

网页版：https://okdata.online/zh/apis/mercari/

2 个接口，每次 $0.0025 到 $0.028。地区：海外。不需要Mercari 美国站账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Mercari 美国站商品搜索](https://okdata.online/zh/apis/mercari/products/search/) | `mercari.search.products` | Product[] | $0.028/次 · 每页约 20 个商品 |
| [Mercari 美国站商品详情](https://okdata.online/zh/apis/mercari/products/get/) | `mercari.get.product` | Product | $0.0025/次 |

## 适合做什么

- 选品定价: `mercari.search.products`, `mercari.get.product`
- 竞品监控: `mercari.search.products`
