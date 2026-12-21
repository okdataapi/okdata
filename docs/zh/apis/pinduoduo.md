# 拼多多 API

> 国内低价电商平台：百亿补贴商品和补贴判定、限时秒杀、频道商品、直播间和选品分类。

网页版：https://okdata.online/zh/apis/pinduoduo/

16 个接口，每次 $0.007 到 $0.06。地区：中国大陆。不需要拼多多账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [拼多多百亿补贴商品](https://okdata.online/zh/apis/pinduoduo/subsidy/products/list/) | `pinduoduo.list.subsidy_products` | Product[] | $0.06/次 · 每页约 20 个商品 |
| [拼多多百亿补贴判定](https://okdata.online/zh/apis/pinduoduo/subsidy/checks/list/) | `pinduoduo.list.subsidy_checks` | Product[] | $0.012/次 · 每页约 2 个商品 |
| [拼多多限时秒杀商品](https://okdata.online/zh/apis/pinduoduo/flash_sales/products/list/) | `pinduoduo.list.flash_sale_products` | Product[] | $0.06/次 · 每页约 18 个商品 |
| [拼多多频道栏目](https://okdata.online/zh/apis/pinduoduo/channels/list/) | `pinduoduo.list.channels` | ProductCategory[] | $0.007/次 · 每页约 320 条结果 |
| [拼多多频道栏目商品](https://okdata.online/zh/apis/pinduoduo/channels/products/list/) | `pinduoduo.list.channel_products` | Product[] | $0.06/次 · 每页约 20 个商品 |
| [拼多多直播间榜](https://okdata.online/zh/apis/pinduoduo/live/rooms/list/) | `pinduoduo.list.live_rooms` | LiveRoom[] | $0.06/次 · 每页约 16 条结果 |
| [拼多多选品分类](https://okdata.online/zh/apis/pinduoduo/categories/selection/list/) | `pinduoduo.list.selection_categories` | ProductCategory[] | $0.007/次 · 每页约 218 条结果 |
| [拼多多商品搜索](https://okdata.online/zh/apis/pinduoduo/products/search/) | `pinduoduo.search.products` | Product[] | $0.012/次 · 每页约 20 个商品 |
| [拼多多搜索联想词](https://okdata.online/zh/apis/pinduoduo/keywords/related/) | `pinduoduo.related.keywords` | KeywordRelated[] | $0.007/次 · 每页约 20 条结果 |
| [拼多多热搜词](https://okdata.online/zh/apis/pinduoduo/trends/list/) | `pinduoduo.list.trends` | Trend[] | $0.007/次 · 每页约 20 条榜单 |
| [拼多多商品类目树](https://okdata.online/zh/apis/pinduoduo/categories/list/) | `pinduoduo.list.categories` | ProductCategory[] | $0.007/次 · 每页约 588 条结果 |
| [拼多多类目商品](https://okdata.online/zh/apis/pinduoduo/categories/products/list/) | `pinduoduo.list.category_products` | Product[] | $0.012/次 · 每页约 20 个商品 |
| [拼多多首页推荐](https://okdata.online/zh/apis/pinduoduo/home/products/list/) | `pinduoduo.list.home_products` | Product[] | $0.022/次 · 每页约 20 个商品 |
| [拼多多商品评价](https://okdata.online/zh/apis/pinduoduo/products/reviews/list/) | `pinduoduo.list.product_reviews` | Review[] | $0.035/次 · 每页约 10 条评价 |
| [拼多多店铺详情](https://okdata.online/zh/apis/pinduoduo/shops/get/) | `pinduoduo.get.shop` | Shop | $0.012/次 |
| [拼多多店铺商品](https://okdata.online/zh/apis/pinduoduo/shops/products/list/) | `pinduoduo.list.shop_products` | Product[] | $0.012/次 · 每页约 20 个商品 |

## 适合做什么

- 选品定价: `pinduoduo.list.subsidy_products`, `pinduoduo.list.subsidy_checks`, `pinduoduo.list.flash_sale_products`, `pinduoduo.list.channels`, `pinduoduo.list.channel_products`, `pinduoduo.list.selection_categories`, `pinduoduo.search.products`, `pinduoduo.related.keywords`, `pinduoduo.list.trends`, `pinduoduo.list.categories`, `pinduoduo.list.category_products`, `pinduoduo.list.home_products`, `pinduoduo.list.product_reviews`, `pinduoduo.get.shop`, `pinduoduo.list.shop_products`
- 竞品监控: `pinduoduo.list.subsidy_products`, `pinduoduo.list.flash_sale_products`, `pinduoduo.list.channel_products`, `pinduoduo.list.live_rooms`, `pinduoduo.search.products`, `pinduoduo.list.category_products`, `pinduoduo.get.shop`, `pinduoduo.list.shop_products`
- 热点研究: `pinduoduo.related.keywords`, `pinduoduo.list.trends`, `pinduoduo.list.home_products`
- 口碑分析: `pinduoduo.list.product_reviews`
