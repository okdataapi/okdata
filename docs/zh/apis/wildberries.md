# Wildberries API

> 俄罗斯最大的电商平台：商品页面信息（图片、参数和尺码表）、买家评价（含优缺点），以及买家提问和卖家的回答。

网页版：https://okdata.online/zh/apis/wildberries/

3 个接口，每次 $0.0025 到 $0.012。地区：海外。不需要Wildberries账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Wildberries 商品详情](https://okdata.online/zh/apis/wildberries/products/get/) | `wildberries.get.product` | Product | $0.0025/次 |
| [Wildberries 商品评价](https://okdata.online/zh/apis/wildberries/products/reviews/list/) | `wildberries.list.product_reviews` | Review[] | $0.012/次 · 每页约 20 条评价 |
| [Wildberries 商品问答](https://okdata.online/zh/apis/wildberries/products/questions/list/) | `wildberries.list.product_questions` | Question[] | $0.012/次 · 每页约 20 条结果 |

## 适合做什么

- 选品定价: `wildberries.get.product`, `wildberries.list.product_reviews`, `wildberries.list.product_questions`
- 口碑分析: `wildberries.list.product_reviews`, `wildberries.list.product_questions`
