# Ozon API

> 俄罗斯最大的电商平台之一（ozon.ru）：按关键词搜商品（卢布价格、折扣、评分和剩余库存），以及单个商品的用卡价和不用卡价、是否有货、规格参数、可选款式、描述、图片，以及卖家的评分和订单数。

网页版：https://okdata.online/zh/apis/ozon/

2 个接口，每次 $0.0035 到 $0.035。地区：海外。不需要Ozon账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Ozon 商品搜索](https://okdata.online/zh/apis/ozon/products/search/) | `ozon.search.products` | Product[] | $0.035/次 · 每页约 20 个商品 |
| [Ozon 商品详情](https://okdata.online/zh/apis/ozon/products/get/) | `ozon.get.product` | Product | $0.0035/次 |

## 适合做什么

- 选品定价: `ozon.search.products`, `ozon.get.product`
- 竞品监控: `ozon.search.products`, `ozon.get.product`
