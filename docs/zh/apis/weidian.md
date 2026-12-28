# 微店 API

> 国内小商家和品牌在微信里开店的平台：商品详情（各规格价格和库存）、买家评价、店铺资料和店铺在售商品。

网页版：https://okdata.online/zh/apis/weidian/

4 个接口，每次 $0.0025 到 $0.045。地区：中国大陆。不需要微店账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [微店商品详情](https://okdata.online/zh/apis/weidian/products/get/) | `weidian.get.product` | Product | $0.0025/次 |
| [微店商品评价](https://okdata.online/zh/apis/weidian/products/reviews/list/) | `weidian.list.product_reviews` | Review[] | $0.045/次 · 每页约 20 条评价 |
| [微店店铺资料](https://okdata.online/zh/apis/weidian/shops/get/) | `weidian.get.shop` | Shop | $0.012/次 |
| [微店店铺商品](https://okdata.online/zh/apis/weidian/shops/products/list/) | `weidian.list.shop_products` | Product[] | $0.022/次 · 每页约 20 个商品 |

## 适合做什么

- 选品定价: `weidian.get.product`, `weidian.list.product_reviews`, `weidian.list.shop_products`
- 竞品监控: `weidian.get.product`, `weidian.get.shop`, `weidian.list.shop_products`
- 口碑分析: `weidian.list.product_reviews`
