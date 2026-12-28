# 转转 API

> 国内二手手机数码交易和回收平台：官方验机商品和验机报告、卖家主页、机型二手行情、买家评价、成交记录和验机记录、回收估价、回收行情和价目表、回收成交记录、回收热门机型、压价瑕疵、黄金回收价、热销机型榜、新上架商品、同款在售和品类品牌机型目录。

网页版：https://okdata.online/zh/apis/zhuanzhuan/

21 个接口，每次 $0.007 到 $0.06。地区：中国大陆。不需要转转账号或 Cookie。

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
| [转转机型成交记录](https://okdata.online/zh/apis/zhuanzhuan/models/deals/list/) | `zhuanzhuan.list.model_deals` | PricePoint[] | $0.06/次 · 每页约 40 条结果 |
| [转转机型验机记录](https://okdata.online/zh/apis/zhuanzhuan/models/inspections/list/) | `zhuanzhuan.list.model_inspections` | Snippet[] | $0.06/次 · 每页约 40 条结果 |
| [转转回收成交记录](https://okdata.online/zh/apis/zhuanzhuan/trade_in/deals/list/) | `zhuanzhuan.list.trade_in_deals` | PricePoint[] | $0.06/次 · 每页约 10 条结果 |
| [转转回收行情](https://okdata.online/zh/apis/zhuanzhuan/trade_in/market/list/) | `zhuanzhuan.list.trade_in_market` | PriceQuote[] | $0.06/次 · 每页约 20 条结果 |
| [转转回收价目表](https://okdata.online/zh/apis/zhuanzhuan/trade_in/prices/list/) | `zhuanzhuan.list.trade_in_prices` | PriceQuote[] | $0.06/次 · 每页约 4000 条结果 |
| [转转机型回收参考价](https://okdata.online/zh/apis/zhuanzhuan/trade_in/quote/get/) | `zhuanzhuan.get.trade_in_quote` | PriceQuote | $0.035/次 |
| [转转回收热门机型榜](https://okdata.online/zh/apis/zhuanzhuan/trade_in/models/trending/) | `zhuanzhuan.trending.trade_in_models` | PriceQuote[] | $0.06/次 · 每页约 10 条结果 |
| [转转回收瑕疵影响榜](https://okdata.online/zh/apis/zhuanzhuan/trade_in/defects/list/) | `zhuanzhuan.list.trade_in_defects` | Snippet[] | $0.06/次 · 每页约 8 条结果 |
| [转转热销机型榜](https://okdata.online/zh/apis/zhuanzhuan/bestsellers/list/) | `zhuanzhuan.list.bestsellers` | PriceQuote[] | $0.06/次 · 每页约 20 条结果 |
| [转转新上架商品](https://okdata.online/zh/apis/zhuanzhuan/products/new/list/) | `zhuanzhuan.list.new_products` | Product[] | $0.06/次 · 每页约 10 个商品 |
| [转转同款在售](https://okdata.online/zh/apis/zhuanzhuan/products/offers/list/) | `zhuanzhuan.list.product_offers` | Product[] | $0.06/次 · 每页约 10 个商品 |
| [转转品类、品牌和机型](https://okdata.online/zh/apis/zhuanzhuan/categories/list/) | `zhuanzhuan.list.categories` | ProductCategory[] | $0.007/次 · 每页约 100 条结果 |

## 适合做什么

- 选品定价: `zhuanzhuan.search.products`, `zhuanzhuan.get.product`, `zhuanzhuan.list.seller_products`, `zhuanzhuan.search.models`, `zhuanzhuan.history.model_prices`, `zhuanzhuan.list.model_reviews`, `zhuanzhuan.list.model_deals`, `zhuanzhuan.list.model_inspections`, `zhuanzhuan.list.trade_in_deals`, `zhuanzhuan.list.trade_in_market`, `zhuanzhuan.list.trade_in_prices`, `zhuanzhuan.get.trade_in_quote`, `zhuanzhuan.trending.trade_in_models`, `zhuanzhuan.list.trade_in_defects`, `zhuanzhuan.list.bestsellers`, `zhuanzhuan.list.new_products`, `zhuanzhuan.list.product_offers`, `zhuanzhuan.list.categories`
- 竞品监控: `zhuanzhuan.search.products`, `zhuanzhuan.get.seller`, `zhuanzhuan.list.seller_products`, `zhuanzhuan.list.product_offers`
- 热点研究: `zhuanzhuan.history.model_prices`, `zhuanzhuan.get.gold_price`, `zhuanzhuan.list.trends`, `zhuanzhuan.list.model_deals`, `zhuanzhuan.list.trade_in_market`, `zhuanzhuan.get.trade_in_quote`, `zhuanzhuan.trending.trade_in_models`, `zhuanzhuan.list.bestsellers`, `zhuanzhuan.list.new_products`
- 口碑分析: `zhuanzhuan.list.model_reviews`, `zhuanzhuan.list.trade_in_deals`
