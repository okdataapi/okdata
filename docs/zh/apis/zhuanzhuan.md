# 转转 API

> 国内二手手机数码交易和回收平台：官方验机商品和验机报告、卖家主页、机型二手行情和买家评价、回收估价和黄金回收价。

网页版：https://okdata.online/zh/apis/zhuanzhuan/

9 个接口，每次 $0.007 到 $0.06。地区：中国大陆。不需要转转账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [转转官方验商品搜索](https://okdata.online/zh/apis/zhuanzhuan/products/search/) | `zhuanzhuan.search.products` | Product[] | $0.06/次 · 每页约 16 个商品 |
| [转转商品详情和验机报告](https://okdata.online/zh/apis/zhuanzhuan/products/get/) | `zhuanzhuan.get.product` | Product | $0.035/次 |
| [转转卖家主页](https://okdata.online/zh/apis/zhuanzhuan/sellers/get/) | `zhuanzhuan.get.seller` | Account | $0.012/次 |
| [转转卖家在售商品](https://okdata.online/zh/apis/zhuanzhuan/sellers/products/list/) | `zhuanzhuan.list.seller_products` | Product[] | $0.06/次 · 每页约 16 个商品 |
| [转转回收机型搜索](https://okdata.online/zh/apis/zhuanzhuan/models/search/) | `zhuanzhuan.search.models` | PriceQuote[] | $0.06/次 · 每页约 50 条结果 |
| [转转机型二手行情](https://okdata.online/zh/apis/zhuanzhuan/models/prices/history/) | `zhuanzhuan.history.model_prices` | PriceQuote[] | $0.035/次 · 每页约 2 条结果 |
| [转转机型买家评价](https://okdata.online/zh/apis/zhuanzhuan/models/reviews/list/) | `zhuanzhuan.list.model_reviews` | Review[] | $0.035/次 · 每页约 23 条评价 |
| [转转黄金回收价](https://okdata.online/zh/apis/zhuanzhuan/gold/price/get/) | `zhuanzhuan.get.gold_price` | PriceQuote | $0.035/次 |
| [转转搜索热词](https://okdata.online/zh/apis/zhuanzhuan/trends/list/) | `zhuanzhuan.list.trends` | Trend[] | $0.007/次 · 每页约 20 条榜单 |

## 适合做什么

- 选品定价: `zhuanzhuan.search.products`, `zhuanzhuan.get.product`, `zhuanzhuan.list.seller_products`, `zhuanzhuan.search.models`, `zhuanzhuan.history.model_prices`, `zhuanzhuan.list.model_reviews`
- 竞品监控: `zhuanzhuan.search.products`, `zhuanzhuan.get.seller`, `zhuanzhuan.list.seller_products`
- 热点研究: `zhuanzhuan.history.model_prices`, `zhuanzhuan.get.gold_price`, `zhuanzhuan.list.trends`
- 口碑分析: `zhuanzhuan.list.model_reviews`
