# Xianyu (Goofish) API

> Second-hand listings: search, asking prices and sellers, trending searches and search suggestions.

Canonical page: https://okdata.online/apis/xianyu/

7 endpoints, $0.0025 to $0.06 per call. Region: Mainland China. No Xianyu (Goofish) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Xianyu listing search](https://okdata.online/apis/xianyu/products/search/) | `xianyu.products.search` | Product[] | $0.035 per call · about 10 products per page |
| [Xianyu listing details](https://okdata.online/apis/xianyu/products/get/) | `xianyu.products.get` | Product | $0.035 per call |
| [Xianyu home feed](https://okdata.online/apis/xianyu/home/products/list/) | `xianyu.list.home_products` | Product[] | $0.005 per call · about 20 products per page |
| [Xianyu home channels](https://okdata.online/apis/xianyu/channels/products/list/) | `xianyu.list.channel_products` | Product[] | $0.06 per call · about 30 products per page |
| [Xianyu trending searches](https://okdata.online/apis/xianyu/trends/list/) | `xianyu.list.trends` | Trend[] | $0.0025 per call · about 10 board entries per page |
| [Xianyu search suggestions](https://okdata.online/apis/xianyu/suggestions/list/) | `xianyu.list.search_suggestions` | Trend[] | $0.007 per call · about 10 board entries per page |
| [Xianyu seller listings](https://okdata.online/apis/xianyu/sellers/products/list/) | `xianyu.list.seller_products` | Product[] | $0.005 per call · about 10 products per page |

## Good for

- Product research: `xianyu.products.search`, `xianyu.products.get`, `xianyu.list.home_products`, `xianyu.list.channel_products`, `xianyu.list.trends`, `xianyu.list.search_suggestions`, `xianyu.list.seller_products`
- Trend research: `xianyu.products.search`, `xianyu.list.home_products`, `xianyu.list.channel_products`, `xianyu.list.trends`, `xianyu.list.search_suggestions`
- Competitor monitoring: `xianyu.list.seller_products`
