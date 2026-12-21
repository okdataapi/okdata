# Xianyu (Goofish) API

> Second-hand listings: search, asking prices and sellers.

Canonical page: https://okdata.online/apis/xianyu/

4 endpoints, $0.005 to $0.06 per call. Region: Mainland China. No Xianyu (Goofish) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Xianyu listing search](https://okdata.online/apis/xianyu/products/search/) | `xianyu.products.search` | Product[] | $0.035 per call · about 10 products per page |
| [Xianyu listing details](https://okdata.online/apis/xianyu/products/get/) | `xianyu.products.get` | Product | $0.035 per call |
| [Xianyu home feed](https://okdata.online/apis/xianyu/home/products/list/) | `xianyu.list.home_products` | Product[] | $0.005 per call · about 20 products per page |
| [Xianyu home channels](https://okdata.online/apis/xianyu/channels/products/list/) | `xianyu.list.channel_products` | Product[] | $0.06 per call · about 30 products per page |

## Good for

- Product research: `xianyu.products.search`, `xianyu.products.get`, `xianyu.list.home_products`, `xianyu.list.channel_products`
- Trend research: `xianyu.products.search`, `xianyu.list.home_products`, `xianyu.list.channel_products`
