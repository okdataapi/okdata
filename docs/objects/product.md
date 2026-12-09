# Product

> A product in a platform shop: price, units sold, rating and shop.

Canonical page: https://okdata.online/docs/objects/product/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | Product ID in the shop. |
| `url` | string | Product page. |
| `title` | string | Product title. |
| `price` | number \| null | Current price (the lowest variant), in the currency given. |
| `original_price` | number \| null | List price before discount, where shown. |
| `currency` | string \| null | ISO 4217 currency code. |
| `sold` | integer \| null | Units sold, as the shop shows it. |
| `rating` | number \| null | Average stars, 0 to 5. |
| `reviews` | integer \| null | Number of reviews. |
| `images` | string[] \| null | Product image URLs. |
| `shop` | ShopRef | Who sells it. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### ShopRef

| Field | Type | Description |
|---|---|---|
| `id` | string \| null | Shop or seller ID. |
| `name` | string \| null | Shop name. |
| `url` | string \| null | Shop page. |

## Endpoints that return a Product

- [TikTok Shop product search](https://okdata.online/apis/tiktok/shop/products/search/) (`tiktok.shop.products.search`): $0.004 per call · about 20 products per page
- [TikTok Shop product detail](https://okdata.online/apis/tiktok/shop/products/get/) (`tiktok.shop.products.get`): $0.003 per call
- [Xiaohongshu shop product search](https://okdata.online/apis/xiaohongshu/shop/products/search/) (`xiaohongshu.shop.products.search`): $0.02 per call · about 20 products per page
- [Xiaohongshu shop product detail](https://okdata.online/apis/xiaohongshu/shop/products/get/) (`xiaohongshu.shop.products.get`): $0.02 per call
- [TikTok Shop seller products](https://okdata.online/apis/tiktok/shop/sellers/products/list/) (`tiktok.shop.sellers.products.list`): $0.002 per call · about 20 products per page
- [Amazon product search](https://okdata.online/apis/amazon/products/search/) (`amazon.products.search`): $0.015 per call · about 48 products per page
- [Amazon product details](https://okdata.online/apis/amazon/products/get/) (`amazon.products.get`): $0.015 per call
- [Amazon Best Sellers](https://okdata.online/apis/amazon/bestsellers/list/) (`amazon.bestsellers.list`): $0.015 per call · about 50 products per page
- [Amazon category products](https://okdata.online/apis/amazon/categories/products/list/) (`amazon.categories.products.list`): $0.029 per call · about 48 products per page
- [AliExpress product search](https://okdata.online/apis/aliexpress/products/search/) (`aliexpress.products.search`): $0.002 per call · about 20 products per page
- [AliExpress product details](https://okdata.online/apis/aliexpress/products/get/) (`aliexpress.products.get`): $0.002 per call
- [Taobao product search](https://okdata.online/apis/taobao/products/search/) (`taobao.products.search`): $0.058 per call · about 10 products per page
- [Taobao product details](https://okdata.online/apis/taobao/products/get/) (`taobao.products.get`): $0.043 per call
- [Taobao shop products](https://okdata.online/apis/taobao/shops/products/list/) (`taobao.shops.products.list`): $0.058 per call · about 60 products per page
- [1688 product search](https://okdata.online/apis/alibaba_1688/products/search/) (`alibaba_1688.products.search`): $0.029 per call · about 20 products per page
- [1688 product details](https://okdata.online/apis/alibaba_1688/products/get/) (`alibaba_1688.products.get`): $0.029 per call
- [1688 supplier products](https://okdata.online/apis/alibaba_1688/shops/products/list/) (`alibaba_1688.shops.products.list`): $0.029 per call · about 20 products per page
- [Xianyu listing search](https://okdata.online/apis/xianyu/products/search/) (`xianyu.products.search`): $0.029 per call · about 10 products per page
- [Xianyu listing details](https://okdata.online/apis/xianyu/products/get/) (`xianyu.products.get`): $0.029 per call
- [Douyin Shop product search](https://okdata.online/apis/douyin_shop/products/search/) (`douyin_shop.products.search`): $0.072 per call · about 30 products per page
- [Douyin Shop product details](https://okdata.online/apis/douyin_shop/products/get/) (`douyin_shop.products.get`): $0.052 per call
- [Douyin Shop store products](https://okdata.online/apis/douyin_shop/shops/products/list/) (`douyin_shop.shops.products.list`): $0.058 per call · about 10 products per page
- [JD.com product search](https://okdata.online/apis/jd/products/search/) (`jd.products.search`): $0.043 per call · about 48 products per page
- [JD.com product details](https://okdata.online/apis/jd/products/get/) (`jd.products.get`): $0.115 per call
- [JD.com price](https://okdata.online/apis/jd/products/prices/get/) (`jd.products.prices.get`): $0.429 per call · about 1 products per page
- [JD.com shop products](https://okdata.online/apis/jd/shops/products/list/) (`jd.shops.products.list`): $0.058 per call · about 24 products per page
- [1688 image search](https://okdata.online/apis/alibaba_1688/products/search_by_image/) (`alibaba_1688.products.search_by_image`): $0.029 per call · about 20 products per page
- [1688 cross-border product search](https://okdata.online/apis/alibaba_1688/cross_border/products/search/) (`alibaba_1688.cross_border.products.search`): $0.029 per call · about 20 products per page
- [1688 cross-border image search](https://okdata.online/apis/alibaba_1688/cross_border/products/search_by_image/) (`alibaba_1688.cross_border.products.search_by_image`): $0.029 per call · about 20 products per page
- [1688 category products](https://okdata.online/apis/alibaba_1688/categories/products/list/) (`alibaba_1688.categories.products.list`): $0.029 per call · about 20 products per page
- [App Store app details](https://okdata.online/apis/app_store/apps/get/) (`app_store.apps.get`): $0.001 per call
- [TikTok LIVE shopping bag](https://okdata.online/apis/tiktok/live/rooms/products/list/) (`tiktok.live.rooms.products.list`): $0.002 per call · about 15 products per page
- [Kuaishou shopping board: hot products](https://okdata.online/apis/kuaishou/live/products/trending/) (`kuaishou.live.products.trending`): $0.002 per call · about 50 products per page
- [Google Shopping search](https://okdata.online/apis/google/shopping/search/) (`google.shopping.search`): $0.01 per call · about 40 products per page
- [TikTok Shop hot sellers](https://okdata.online/apis/tiktok/shop/products/trending/) (`tiktok.shop.products.trending`): $0.002 per call · about 20 products per page
- [TikTok Shop category products](https://okdata.online/apis/tiktok/shop/categories/products/list/) (`tiktok.shop.categories.products.list`): $0.002 per call · about 15 products per page
- [Shopee product search](https://okdata.online/apis/shopee/products/search/) (`shopee.products.search`): $0.013 per call · about 20 products per page
- [Shopee product details](https://okdata.online/apis/shopee/products/get/) (`shopee.products.get`): $0.003 per call
- [Shopee shop products](https://okdata.online/apis/shopee/shops/products/list/) (`shopee.shops.products.list`): $0.003 per call · about 20 products per page
- [eBay listing search](https://okdata.online/apis/ebay/products/search/) (`ebay.products.search`): $0.003 per call · about 20 products per page
- [eBay listing details](https://okdata.online/apis/ebay/products/get/) (`ebay.products.get`): $0.002 per call
- [eBay sold listings](https://okdata.online/apis/ebay/products/sold/list/) (`ebay.products.sold.list`): $0.003 per call · about 20 products per page
- [eBay seller listings](https://okdata.online/apis/ebay/shops/products/list/) (`ebay.shops.products.list`): $0.003 per call · about 20 products per page
- [G2 software search](https://okdata.online/apis/g2/products/search/) (`g2.products.search`): $0.003 per call · about 10 products per page
- [G2 software profile](https://okdata.online/apis/g2/products/get/) (`g2.products.get`): $0.003 per call
- [Google Play app search](https://okdata.online/apis/google_play/apps/search/) (`google_play.apps.search`): $0.003 per call · about 20 products per page
- [Google Play app details](https://okdata.online/apis/google_play/apps/get/) (`google_play.apps.get`): $0.003 per call
- [Walmart product search](https://okdata.online/apis/walmart/products/search/) (`walmart.products.search`): $0.003 per call · about 20 products per page
- [Walmart product details](https://okdata.online/apis/walmart/products/get/) (`walmart.products.get`): $0.003 per call
- [Etsy listing search](https://okdata.online/apis/etsy/products/search/) (`etsy.products.search`): $0.003 per call · about 20 products per page
- [Etsy listing details](https://okdata.online/apis/etsy/products/get/) (`etsy.products.get`): $0.003 per call
- [Temu product search](https://okdata.online/apis/temu/products/search/) (`temu.products.search`): $0.003 per call · about 40 products per page
- [Temu product details](https://okdata.online/apis/temu/products/get/) (`temu.products.get`): $0.005 per call
- [Amazon seller products](https://okdata.online/apis/amazon/sellers/products/list/) (`amazon.sellers.products.list`): $0.02 per call · about 16 products per page
