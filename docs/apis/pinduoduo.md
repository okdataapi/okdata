# Pinduoduo (拼多多) API

> China's discount marketplace: the Ten Billion Subsidy list and a subsidy check, flash sales, channel products, live rooms and categories.

Canonical page: https://okdata.online/apis/pinduoduo/

16 endpoints, $0.007 to $0.06 per call. Region: Mainland China. No Pinduoduo (拼多多) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Pinduoduo Ten Billion Subsidy products](https://okdata.online/apis/pinduoduo/subsidy/products/list/) | `pinduoduo.list.subsidy_products` | Product[] | $0.06 per call · about 20 products per page |
| [Pinduoduo subsidy check](https://okdata.online/apis/pinduoduo/subsidy/checks/list/) | `pinduoduo.list.subsidy_checks` | Product[] | $0.012 per call · about 2 products per page |
| [Pinduoduo flash sale products](https://okdata.online/apis/pinduoduo/flash_sales/products/list/) | `pinduoduo.list.flash_sale_products` | Product[] | $0.06 per call · about 18 products per page |
| [Pinduoduo channel sections](https://okdata.online/apis/pinduoduo/channels/list/) | `pinduoduo.list.channels` | ProductCategory[] | $0.007 per call · about 320 results per page |
| [Pinduoduo channel section products](https://okdata.online/apis/pinduoduo/channels/products/list/) | `pinduoduo.list.channel_products` | Product[] | $0.06 per call · about 20 products per page |
| [Pinduoduo live rooms](https://okdata.online/apis/pinduoduo/live/rooms/list/) | `pinduoduo.list.live_rooms` | LiveRoom[] | $0.06 per call · about 16 results per page |
| [Pinduoduo selection categories](https://okdata.online/apis/pinduoduo/categories/selection/list/) | `pinduoduo.list.selection_categories` | ProductCategory[] | $0.007 per call · about 218 results per page |
| [Pinduoduo product search](https://okdata.online/apis/pinduoduo/products/search/) | `pinduoduo.search.products` | Product[] | $0.012 per call · about 20 products per page |
| [Pinduoduo search suggestions](https://okdata.online/apis/pinduoduo/keywords/related/) | `pinduoduo.related.keywords` | KeywordRelated[] | $0.007 per call · about 20 results per page |
| [Pinduoduo trending searches](https://okdata.online/apis/pinduoduo/trends/list/) | `pinduoduo.list.trends` | Trend[] | $0.007 per call · about 20 board entries per page |
| [Pinduoduo category tree](https://okdata.online/apis/pinduoduo/categories/list/) | `pinduoduo.list.categories` | ProductCategory[] | $0.007 per call · about 588 results per page |
| [Pinduoduo category products](https://okdata.online/apis/pinduoduo/categories/products/list/) | `pinduoduo.list.category_products` | Product[] | $0.012 per call · about 20 products per page |
| [Pinduoduo home feed](https://okdata.online/apis/pinduoduo/home/products/list/) | `pinduoduo.list.home_products` | Product[] | $0.022 per call · about 20 products per page |
| [Pinduoduo product reviews](https://okdata.online/apis/pinduoduo/products/reviews/list/) | `pinduoduo.list.product_reviews` | Review[] | $0.035 per call · about 10 reviews per page |
| [Pinduoduo shop details](https://okdata.online/apis/pinduoduo/shops/get/) | `pinduoduo.get.shop` | Shop | $0.012 per call |
| [Pinduoduo shop products](https://okdata.online/apis/pinduoduo/shops/products/list/) | `pinduoduo.list.shop_products` | Product[] | $0.012 per call · about 20 products per page |

## Good for

- Product research: `pinduoduo.list.subsidy_products`, `pinduoduo.list.subsidy_checks`, `pinduoduo.list.flash_sale_products`, `pinduoduo.list.channels`, `pinduoduo.list.channel_products`, `pinduoduo.list.selection_categories`, `pinduoduo.search.products`, `pinduoduo.related.keywords`, `pinduoduo.list.trends`, `pinduoduo.list.categories`, `pinduoduo.list.category_products`, `pinduoduo.list.home_products`, `pinduoduo.list.product_reviews`, `pinduoduo.get.shop`, `pinduoduo.list.shop_products`
- Competitor monitoring: `pinduoduo.list.subsidy_products`, `pinduoduo.list.flash_sale_products`, `pinduoduo.list.channel_products`, `pinduoduo.list.live_rooms`, `pinduoduo.search.products`, `pinduoduo.list.category_products`, `pinduoduo.get.shop`, `pinduoduo.list.shop_products`
- Trend research: `pinduoduo.related.keywords`, `pinduoduo.list.trends`, `pinduoduo.list.home_products`
- Word of mouth: `pinduoduo.list.product_reviews`
