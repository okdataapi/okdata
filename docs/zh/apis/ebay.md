# eBay API

> 在售商品、商品详情、商品的真实成交价、卖家的在售商品和买家给卖家的评价，以及搜索联想词。

网页版：https://okdata.online/zh/apis/ebay/

7 个接口，每次 $0.0025 到 $0.007。地区：海外。不需要eBay账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [eBay 商品搜索](https://okdata.online/zh/apis/ebay/products/search/) | `ebay.products.search` | Product[] | $0.0035/次 · 每页约 20 个商品 |
| [eBay 商品详情](https://okdata.online/zh/apis/ebay/products/get/) | `ebay.products.get` | Product | $0.0025/次 |
| [eBay 已售商品](https://okdata.online/zh/apis/ebay/products/sold/list/) | `ebay.products.sold.list` | Product[] | $0.0035/次 · 每页约 20 个商品 |
| [eBay 卖家资料](https://okdata.online/zh/apis/ebay/sellers/get/) | `ebay.get.seller` | Shop | $0.0025/次 |
| [eBay 卖家已售商品](https://okdata.online/zh/apis/ebay/sellers/sold/list/) | `ebay.list.seller_sold_products` | Product[] | $0.005/次 · 每页约 100 个商品 |
| [eBay 搜索联想词](https://okdata.online/zh/apis/ebay/suggestions/list/) | `ebay.list.search_suggestions` | Trend[] | $0.007/次 · 每页约 10 条榜单 |
| [eBay 卖家收到的评价](https://okdata.online/zh/apis/ebay/sellers/reviews/list/) | `ebay.list.seller_reviews` | Review[] | $0.0025/次 · 每页约 25 条评价 |

## 适合做什么

- 选品定价: `ebay.products.search`, `ebay.products.get`, `ebay.products.sold.list`, `ebay.get.seller`, `ebay.list.seller_sold_products`, `ebay.list.search_suggestions`
- 竞品监控: `ebay.products.search`, `ebay.get.seller`, `ebay.list.seller_sold_products`, `ebay.list.seller_reviews`
- 热点研究: `ebay.products.sold.list`, `ebay.list.search_suggestions`
- 口碑分析: `ebay.list.seller_reviews`
