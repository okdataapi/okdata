# Review

> 买家对商品的一条评价：星级、内容和购买的款式。

网页版：https://okdata.online/zh/docs/objects/review/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 评价 ID。 |
| `product_id` | string | 被评价商品的 ID。 |
| `rating` | number \| null | 星级，1 到 5。 |
| `text` | string | 评价内容；只打星没写字时为空字符串。 |
| `translation` | string \| null | 商城给出的英文译文；商城没给译文时为 null。 |
| `published_at` | string \| null | 发布时间，ISO 8601，UTC（平台只显示日期的为当天）。 |
| `author_name` | string \| null | 商城显示的评价人昵称，常为打码。 |
| `variant` | string \| null | 购买的款式规格。 |
| `images` | string[] \| null | 晒图地址。 |
| `likes` | integer \| null | 评价的点赞数。 |
| `verified_purchase` | boolean \| null | 商城是否标为已验证购买。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 Review 的接口

- [TikTok Shop 商品评价](https://okdata.online/zh/apis/tiktok/shop/products/reviews/list/) (`tiktok.list.shop_product_reviews`): $0.005/次 · 每页约 20 条评价
- [小红书商城商品评价](https://okdata.online/zh/apis/xiaohongshu/shop/products/reviews/list/) (`xiaohongshu.list.shop_product_reviews`): $0.022/次 · 每页约 20 条评价
- [亚马逊商品评论](https://okdata.online/zh/apis/amazon/products/reviews/list/) (`amazon.products.reviews.list`): $0.022/次 · 每页约 10 条评价
- [速卖通商品评价](https://okdata.online/zh/apis/aliexpress/products/reviews/list/) (`aliexpress.products.reviews.list`): $0.0025/次 · 每页约 20 条评价
- [淘宝商品评价](https://okdata.online/zh/apis/taobao/products/reviews/list/) (`taobao.products.reviews.list`): $0.075/次 · 每页约 20 条评价
- [1688 商品评价](https://okdata.online/zh/apis/alibaba_1688/products/reviews/list/) (`alibaba_1688.products.reviews.list`): $0.035/次 · 每页约 10 条评价
- [抖音电商商品评价](https://okdata.online/zh/apis/douyin_shop/products/reviews/list/) (`douyin_shop.products.reviews.list`): $0.06/次 · 每页约 20 条评价
- [1688 工厂评价](https://okdata.online/zh/apis/alibaba_1688/factories/reviews/list/) (`alibaba_1688.list.factory_reviews`): $0.035/次 · 每页约 10 条评价
- [豆瓣影评全文](https://okdata.online/zh/apis/douban/reviews/get/) (`douban.reviews.get`): $0.035/次
- [红果短剧剧评](https://okdata.online/zh/apis/hongguo/series/reviews/list/) (`hongguo.list.series_reviews`): $0.016/次 · 每页约 20 条评价
- [App Store 用户评论](https://okdata.online/zh/apis/app_store/apps/reviews/list/) (`app_store.apps.reviews.list`): $0.0025/次 · 每页约 50 条评价
- [Shopee 商品评价](https://okdata.online/zh/apis/shopee/products/reviews/list/) (`shopee.products.reviews.list`): $0.035/次 · 每页约 20 条评价
- [Trustpilot 评论](https://okdata.online/zh/apis/trustpilot/companies/reviews/list/) (`trustpilot.companies.reviews.list`): $0.0035/次 · 每页约 20 条评价
- [G2 软件评论](https://okdata.online/zh/apis/g2/products/reviews/list/) (`g2.products.reviews.list`): $0.0035/次 · 每页约 20 条评价
- [Yelp 评论](https://okdata.online/zh/apis/yelp/places/reviews/list/) (`yelp.places.reviews.list`): $0.0035/次 · 每页约 10 条评价
- [Tripadvisor 评论](https://okdata.online/zh/apis/tripadvisor/places/reviews/list/) (`tripadvisor.places.reviews.list`): $0.0035/次 · 每页约 20 条评价
- [Google Play 用户评论](https://okdata.online/zh/apis/google_play/apps/reviews/list/) (`google_play.apps.reviews.list`): $0.0035/次 · 每页约 40 条评价
- [Etsy 店铺评价](https://okdata.online/zh/apis/etsy/shops/reviews/list/) (`etsy.shops.reviews.list`): $0.0035/次 · 每页约 20 条评价
- [Booking.com 住客点评](https://okdata.online/zh/apis/booking/hotels/reviews/list/) (`booking.hotels.reviews.list`): $0.0035/次 · 每页约 20 条评价
- [Glassdoor 员工评价](https://okdata.online/zh/apis/glassdoor/companies/reviews/list/) (`glassdoor.companies.reviews.list`): $0.0035/次 · 每页约 20 条评价
- [Indeed 雇主评价](https://okdata.online/zh/apis/indeed/companies/reviews/list/) (`indeed.companies.reviews.list`): $0.0035/次 · 每页约 20 条评价
- [Airbnb 房客评价](https://okdata.online/zh/apis/airbnb/listings/reviews/list/) (`airbnb.listings.reviews.list`): $0.0035/次 · 每页约 20 条评价
- [Product Hunt 产品评价](https://okdata.online/zh/apis/producthunt/products/reviews/list/) (`producthunt.products.reviews.list`): $0.0035/次 · 每页约 20 条评价
- [Google 地图评论](https://okdata.online/zh/apis/google/maps/places/reviews/list/) (`google.maps.places.reviews.list`): $0.0035/次 · 每页约 20 条评价
- [Google Play 图书评论](https://okdata.online/zh/apis/google_play/books/reviews/list/) (`google_play.list.book_reviews`): $0.035/次 · 每页约 1000 条评价
- [阿里巴巴国际站供应商评价](https://okdata.online/zh/apis/alibaba_intl/suppliers/reviews/list/) (`alibaba_intl.list.supplier_reviews`): $0.045/次 · 每页约 20 条评价
- [阿里巴巴国际站商品评价](https://okdata.online/zh/apis/alibaba_intl/products/reviews/list/) (`alibaba_intl.list.product_reviews`): $0.016/次 · 每页约 20 条评价
- [猫眼影片短评](https://okdata.online/zh/apis/maoyan/movies/comments/list/) (`maoyan.list.movie_comments`): $0.035/次 · 每页约 15 条评价
- [拼多多商品评价](https://okdata.online/zh/apis/pinduoduo/products/reviews/list/) (`pinduoduo.list.product_reviews`): $0.035/次 · 每页约 10 条评价
- [亚马逊卖家反馈](https://okdata.online/zh/apis/amazon/sellers/reviews/list/) (`amazon.list.seller_reviews`): $0.0035/次 · 每页约 5 条评价
- [Tokopedia 商品评价](https://okdata.online/zh/apis/tokopedia/products/reviews/list/) (`tokopedia.list.product_reviews`): $0.012/次 · 每页约 20 条评价
- [Trendyol 商品评价](https://okdata.online/zh/apis/trendyol/products/reviews/list/) (`trendyol.list.product_reviews`): $0.022/次 · 每页约 30 条评价
- [B 站游戏评价](https://okdata.online/zh/apis/bilibili/games/reviews/list/) (`bilibili.list.game_reviews`): $0.0025/次 · 每页约 10 条评价
- [转转机型买家评价](https://okdata.online/zh/apis/zhuanzhuan/models/reviews/list/) (`zhuanzhuan.list.model_reviews`): $0.035/次 · 每页约 23 条评价
- [Expedia 酒店评价](https://okdata.online/zh/apis/expedia/hotels/reviews/list/) (`expedia.list.hotel_reviews`): $0.0035/次 · 每页约 20 条评价
- [Trendyol 店铺商品评价](https://okdata.online/zh/apis/trendyol/shops/product_reviews/list/) (`trendyol.list.shop_product_reviews`): $0.007/次 · 每页约 20 条评价
- [B 站番剧点评](https://okdata.online/zh/apis/bilibili/bangumi/reviews/list/) (`bilibili.list.bangumi_reviews`): $0.005/次 · 每页约 6 条评价
- [京东商品评价](https://okdata.online/zh/apis/jd/products/reviews/list/) (`jd.list.product_reviews`): $0.035/次 · 每页约 10 条评价
- [微店商品评价](https://okdata.online/zh/apis/weidian/products/reviews/list/) (`weidian.list.product_reviews`): $0.045/次 · 每页约 20 条评价
- [Tokopedia 店铺商品评价](https://okdata.online/zh/apis/tokopedia/shops/reviews/list/) (`tokopedia.list.shop_reviews`): $0.009/次 · 每页约 20 条评价
- [eBay 卖家收到的评价](https://okdata.online/zh/apis/ebay/sellers/reviews/list/) (`ebay.list.seller_reviews`): $0.0025/次 · 每页约 25 条评价
- [Trendyol 店铺服务评价](https://okdata.online/zh/apis/trendyol/shops/reviews/list/) (`trendyol.list.shop_reviews`): $0.007/次 · 每页约 20 条评价
- [Wildberries 商品评价](https://okdata.online/zh/apis/wildberries/products/reviews/list/) (`wildberries.list.product_reviews`): $0.012/次 · 每页约 20 条评价
- [Facebook 主页评价](https://okdata.online/zh/apis/facebook/pages/reviews/list/) (`facebook.list.page_reviews`): $0.0035/次 · 每页约 20 条评价
- [Naver 地点评价](https://okdata.online/zh/apis/naver/places/reviews/list/) (`naver.list.place_reviews`): $0.0035/次 · 每页约 50 条评价
- [快手小店商品带图评价](https://okdata.online/zh/apis/kuaishou/products/reviews/list/) (`kuaishou.list.product_reviews`): $0.035/次 · 每页约 10 条评价
- [B 站番剧全部点评](https://okdata.online/zh/apis/bilibili/bangumi/reviews/all/list/) (`bilibili.list.all_bangumi_reviews`): $0.022/次 · 每页约 20 条评价
- [Agoda 酒店评价](https://okdata.online/zh/apis/agoda/hotels/reviews/list/) (`agoda.list.hotel_reviews`): $0.0025/次 · 每页约 20 条评价
