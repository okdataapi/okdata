# 闲鱼 API

> 二手商品：搜索、标价和卖家。

网页版：https://okdata.online/zh/apis/xianyu/

4 个接口，每次 $0.005 到 $0.06。地区：中国大陆。不需要闲鱼账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [闲鱼商品搜索](https://okdata.online/zh/apis/xianyu/products/search/) | `xianyu.products.search` | Product[] | $0.035/次 · 每页约 10 个商品 |
| [闲鱼商品详情](https://okdata.online/zh/apis/xianyu/products/get/) | `xianyu.products.get` | Product | $0.035/次 |
| [闲鱼首页推荐](https://okdata.online/zh/apis/xianyu/home/products/list/) | `xianyu.list.home_products` | Product[] | $0.005/次 · 每页约 20 个商品 |
| [闲鱼首页频道](https://okdata.online/zh/apis/xianyu/channels/products/list/) | `xianyu.list.channel_products` | Product[] | $0.06/次 · 每页约 30 个商品 |

## 适合做什么

- 选品定价: `xianyu.products.search`, `xianyu.products.get`, `xianyu.list.home_products`, `xianyu.list.channel_products`
- 热点研究: `xianyu.products.search`, `xianyu.list.home_products`, `xianyu.list.channel_products`
