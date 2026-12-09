# Product

> 平台商城里的一个商品：价格、销量、评分和店铺。

网页版：https://okdata.online/zh/docs/objects/product/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 商品在商城里的 ID。 |
| `url` | string | 商品页面。 |
| `title` | string | 商品标题。 |
| `price` | number \| null | 现价（最低规格），单位见 currency。 |
| `original_price` | number \| null | 折前原价（有的话）。 |
| `currency` | string \| null | ISO 4217 货币代码。 |
| `sold` | integer \| null | 销量，以商城显示为准。 |
| `rating` | number \| null | 平均星级，0 到 5。 |
| `reviews` | integer \| null | 评价数。 |
| `images` | string[] \| null | 商品图片地址。 |
| `shop` | ShopRef | 卖家店铺。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### ShopRef

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string \| null | 店铺或商家 ID。 |
| `name` | string \| null | 店铺名。 |
| `url` | string \| null | 店铺页面。 |

## 返回 Product 的接口

- [TikTok Shop 商品搜索](https://okdata.online/zh/apis/tiktok/shop/products/search/) (`tiktok.shop.products.search`): $0.004/次 · 每页约 20 个商品
- [TikTok Shop 商品详情](https://okdata.online/zh/apis/tiktok/shop/products/get/) (`tiktok.shop.products.get`): $0.003/次
- [小红书商城商品搜索](https://okdata.online/zh/apis/xiaohongshu/shop/products/search/) (`xiaohongshu.shop.products.search`): $0.02/次 · 每页约 20 个商品
- [小红书商城商品详情](https://okdata.online/zh/apis/xiaohongshu/shop/products/get/) (`xiaohongshu.shop.products.get`): $0.02/次
- [TikTok Shop 店铺商品](https://okdata.online/zh/apis/tiktok/shop/sellers/products/list/) (`tiktok.shop.sellers.products.list`): $0.002/次 · 每页约 20 个商品
- [亚马逊商品搜索](https://okdata.online/zh/apis/amazon/products/search/) (`amazon.products.search`): $0.015/次 · 每页约 48 个商品
- [亚马逊商品详情](https://okdata.online/zh/apis/amazon/products/get/) (`amazon.products.get`): $0.015/次
- [亚马逊畅销榜](https://okdata.online/zh/apis/amazon/bestsellers/list/) (`amazon.bestsellers.list`): $0.015/次 · 每页约 50 个商品
- [亚马逊类目商品](https://okdata.online/zh/apis/amazon/categories/products/list/) (`amazon.categories.products.list`): $0.029/次 · 每页约 48 个商品
- [速卖通商品搜索](https://okdata.online/zh/apis/aliexpress/products/search/) (`aliexpress.products.search`): $0.002/次 · 每页约 20 个商品
- [速卖通商品详情](https://okdata.online/zh/apis/aliexpress/products/get/) (`aliexpress.products.get`): $0.002/次
- [淘宝商品搜索](https://okdata.online/zh/apis/taobao/products/search/) (`taobao.products.search`): $0.058/次 · 每页约 10 个商品
- [淘宝商品详情](https://okdata.online/zh/apis/taobao/products/get/) (`taobao.products.get`): $0.043/次
- [淘宝店铺商品](https://okdata.online/zh/apis/taobao/shops/products/list/) (`taobao.shops.products.list`): $0.058/次 · 每页约 60 个商品
- [1688 商品搜索](https://okdata.online/zh/apis/alibaba_1688/products/search/) (`alibaba_1688.products.search`): $0.029/次 · 每页约 20 个商品
- [1688 商品详情](https://okdata.online/zh/apis/alibaba_1688/products/get/) (`alibaba_1688.products.get`): $0.029/次
- [1688 店铺商品](https://okdata.online/zh/apis/alibaba_1688/shops/products/list/) (`alibaba_1688.shops.products.list`): $0.029/次 · 每页约 20 个商品
- [闲鱼商品搜索](https://okdata.online/zh/apis/xianyu/products/search/) (`xianyu.products.search`): $0.029/次 · 每页约 10 个商品
- [闲鱼商品详情](https://okdata.online/zh/apis/xianyu/products/get/) (`xianyu.products.get`): $0.029/次
- [抖音电商商品搜索](https://okdata.online/zh/apis/douyin_shop/products/search/) (`douyin_shop.products.search`): $0.072/次 · 每页约 30 个商品
- [抖音电商商品详情](https://okdata.online/zh/apis/douyin_shop/products/get/) (`douyin_shop.products.get`): $0.052/次
- [抖音电商店铺商品](https://okdata.online/zh/apis/douyin_shop/shops/products/list/) (`douyin_shop.shops.products.list`): $0.058/次 · 每页约 10 个商品
- [京东商品搜索](https://okdata.online/zh/apis/jd/products/search/) (`jd.products.search`): $0.043/次 · 每页约 48 个商品
- [京东商品详情](https://okdata.online/zh/apis/jd/products/get/) (`jd.products.get`): $0.115/次
- [京东查价](https://okdata.online/zh/apis/jd/products/prices/get/) (`jd.products.prices.get`): $0.429/次 · 每页约 1 个商品
- [京东店铺商品](https://okdata.online/zh/apis/jd/shops/products/list/) (`jd.shops.products.list`): $0.058/次 · 每页约 24 个商品
- [1688 以图搜货](https://okdata.online/zh/apis/alibaba_1688/products/search_by_image/) (`alibaba_1688.products.search_by_image`): $0.029/次 · 每页约 20 个商品
- [1688 跨境商品搜索](https://okdata.online/zh/apis/alibaba_1688/cross_border/products/search/) (`alibaba_1688.cross_border.products.search`): $0.029/次 · 每页约 20 个商品
- [1688 跨境以图搜货](https://okdata.online/zh/apis/alibaba_1688/cross_border/products/search_by_image/) (`alibaba_1688.cross_border.products.search_by_image`): $0.029/次 · 每页约 20 个商品
- [1688 类目商品](https://okdata.online/zh/apis/alibaba_1688/categories/products/list/) (`alibaba_1688.categories.products.list`): $0.029/次 · 每页约 20 个商品
- [App Store 应用详情](https://okdata.online/zh/apis/app_store/apps/get/) (`app_store.apps.get`): $0.001/次
- [TikTok 直播间商品](https://okdata.online/zh/apis/tiktok/live/rooms/products/list/) (`tiktok.live.rooms.products.list`): $0.002/次 · 每页约 15 个商品
- [快手购物榜热销商品](https://okdata.online/zh/apis/kuaishou/live/products/trending/) (`kuaishou.live.products.trending`): $0.002/次 · 每页约 50 个商品
- [Google 购物搜索](https://okdata.online/zh/apis/google/shopping/search/) (`google.shopping.search`): $0.01/次 · 每页约 40 个商品
- [TikTok Shop 热卖榜](https://okdata.online/zh/apis/tiktok/shop/products/trending/) (`tiktok.shop.products.trending`): $0.002/次 · 每页约 20 个商品
- [TikTok Shop 类目商品](https://okdata.online/zh/apis/tiktok/shop/categories/products/list/) (`tiktok.shop.categories.products.list`): $0.002/次 · 每页约 15 个商品
- [Shopee 商品搜索](https://okdata.online/zh/apis/shopee/products/search/) (`shopee.products.search`): $0.013/次 · 每页约 20 个商品
- [Shopee 商品详情](https://okdata.online/zh/apis/shopee/products/get/) (`shopee.products.get`): $0.003/次
- [Shopee 店铺商品](https://okdata.online/zh/apis/shopee/shops/products/list/) (`shopee.shops.products.list`): $0.003/次 · 每页约 20 个商品
- [eBay 商品搜索](https://okdata.online/zh/apis/ebay/products/search/) (`ebay.products.search`): $0.003/次 · 每页约 20 个商品
- [eBay 商品详情](https://okdata.online/zh/apis/ebay/products/get/) (`ebay.products.get`): $0.002/次
- [eBay 已售商品](https://okdata.online/zh/apis/ebay/products/sold/list/) (`ebay.products.sold.list`): $0.003/次 · 每页约 20 个商品
- [eBay 卖家在售商品](https://okdata.online/zh/apis/ebay/shops/products/list/) (`ebay.shops.products.list`): $0.003/次 · 每页约 20 个商品
- [G2 软件搜索](https://okdata.online/zh/apis/g2/products/search/) (`g2.products.search`): $0.003/次 · 每页约 10 个商品
- [G2 软件详情](https://okdata.online/zh/apis/g2/products/get/) (`g2.products.get`): $0.003/次
- [Google Play 应用搜索](https://okdata.online/zh/apis/google_play/apps/search/) (`google_play.apps.search`): $0.003/次 · 每页约 20 个商品
- [Google Play 应用详情](https://okdata.online/zh/apis/google_play/apps/get/) (`google_play.apps.get`): $0.003/次
- [Walmart 商品搜索](https://okdata.online/zh/apis/walmart/products/search/) (`walmart.products.search`): $0.003/次 · 每页约 20 个商品
- [Walmart 商品详情](https://okdata.online/zh/apis/walmart/products/get/) (`walmart.products.get`): $0.003/次
- [Etsy 商品搜索](https://okdata.online/zh/apis/etsy/products/search/) (`etsy.products.search`): $0.003/次 · 每页约 20 个商品
- [Etsy 商品详情](https://okdata.online/zh/apis/etsy/products/get/) (`etsy.products.get`): $0.003/次
- [Temu 商品搜索](https://okdata.online/zh/apis/temu/products/search/) (`temu.products.search`): $0.003/次 · 每页约 40 个商品
- [Temu 商品详情](https://okdata.online/zh/apis/temu/products/get/) (`temu.products.get`): $0.005/次
- [Amazon 卖家在售商品](https://okdata.online/zh/apis/amazon/sellers/products/list/) (`amazon.sellers.products.list`): $0.02/次 · 每页约 16 个商品
