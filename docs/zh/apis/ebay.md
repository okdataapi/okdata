# eBay API

> 在售商品、商品详情、商品的真实成交价，以及卖家的在售商品。

网页版：https://okdata.online/zh/apis/ebay/

4 个接口，每次 $0.002 到 $0.003。地区：海外。不需要eBay账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [eBay 商品搜索](https://okdata.online/zh/apis/ebay/products/search/) | `ebay.products.search` | Product[] | $0.003/次 · 每页约 20 个商品 |
| [eBay 商品详情](https://okdata.online/zh/apis/ebay/products/get/) | `ebay.products.get` | Product | $0.002/次 |
| [eBay 已售商品](https://okdata.online/zh/apis/ebay/products/sold/list/) | `ebay.products.sold.list` | Product[] | $0.003/次 · 每页约 20 个商品 |
| [eBay 卖家在售商品](https://okdata.online/zh/apis/ebay/shops/products/list/) | `ebay.shops.products.list` | Product[] | $0.003/次 · 每页约 20 个商品 |

## 适合做什么

- 选品定价: `ebay.products.search`, `ebay.products.get`, `ebay.products.sold.list`
- 竞品监控: `ebay.products.search`, `ebay.shops.products.list`
- 热点研究: `ebay.products.sold.list`
