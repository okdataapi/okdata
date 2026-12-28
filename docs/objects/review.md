# Review

> A buyer's review of a product: stars, text and the variant bought.

Canonical page: https://okdata.online/docs/objects/review/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | Review ID. |
| `product_id` | string | ID of the product reviewed. |
| `rating` | number \| null | Stars, 1 to 5. |
| `text` | string | Review text; empty when the buyer left only stars. |
| `translation` | string \| null | The review in English, as the store translates it; null where the store gives no translation. |
| `published_at` | string \| null | When it was posted, ISO 8601 in UTC (a day for platforms that show only the date). |
| `author_name` | string \| null | Reviewer name as the shop shows it, often masked. |
| `variant` | string \| null | The variant bought. |
| `images` | string[] \| null | Photos attached to the review. |
| `likes` | integer \| null | Likes on the review. |
| `verified_purchase` | boolean \| null | Whether the shop marks it as a verified purchase. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a Review

- [TikTok Shop product reviews](https://okdata.online/apis/tiktok/shop/products/reviews/list/) (`tiktok.list.shop_product_reviews`): $0.005 per call · about 20 reviews per page
- [Xiaohongshu shop product reviews](https://okdata.online/apis/xiaohongshu/shop/products/reviews/list/) (`xiaohongshu.list.shop_product_reviews`): $0.022 per call · about 20 reviews per page
- [Amazon product reviews](https://okdata.online/apis/amazon/products/reviews/list/) (`amazon.products.reviews.list`): $0.022 per call · about 10 reviews per page
- [AliExpress product reviews](https://okdata.online/apis/aliexpress/products/reviews/list/) (`aliexpress.products.reviews.list`): $0.0025 per call · about 20 reviews per page
- [Taobao product reviews](https://okdata.online/apis/taobao/products/reviews/list/) (`taobao.products.reviews.list`): $0.075 per call · about 20 reviews per page
- [1688 product reviews](https://okdata.online/apis/alibaba_1688/products/reviews/list/) (`alibaba_1688.products.reviews.list`): $0.035 per call · about 10 reviews per page
- [Douyin Shop product reviews](https://okdata.online/apis/douyin_shop/products/reviews/list/) (`douyin_shop.products.reviews.list`): $0.06 per call · about 20 reviews per page
- [1688 factory reviews](https://okdata.online/apis/alibaba_1688/factories/reviews/list/) (`alibaba_1688.list.factory_reviews`): $0.035 per call · about 10 reviews per page
- [Douban review full text](https://okdata.online/apis/douban/reviews/get/) (`douban.reviews.get`): $0.035 per call
- [Hongguo series reviews](https://okdata.online/apis/hongguo/series/reviews/list/) (`hongguo.list.series_reviews`): $0.016 per call · about 20 reviews per page
- [App Store reviews](https://okdata.online/apis/app_store/apps/reviews/list/) (`app_store.apps.reviews.list`): $0.0025 per call · about 50 reviews per page
- [Shopee product reviews](https://okdata.online/apis/shopee/products/reviews/list/) (`shopee.products.reviews.list`): $0.035 per call · about 20 reviews per page
- [Trustpilot reviews](https://okdata.online/apis/trustpilot/companies/reviews/list/) (`trustpilot.companies.reviews.list`): $0.0035 per call · about 20 reviews per page
- [G2 software reviews](https://okdata.online/apis/g2/products/reviews/list/) (`g2.products.reviews.list`): $0.0035 per call · about 20 reviews per page
- [Yelp reviews](https://okdata.online/apis/yelp/places/reviews/list/) (`yelp.places.reviews.list`): $0.0035 per call · about 10 reviews per page
- [Tripadvisor reviews](https://okdata.online/apis/tripadvisor/places/reviews/list/) (`tripadvisor.places.reviews.list`): $0.0035 per call · about 20 reviews per page
- [Google Play reviews](https://okdata.online/apis/google_play/apps/reviews/list/) (`google_play.apps.reviews.list`): $0.0035 per call · about 40 reviews per page
- [Etsy shop reviews](https://okdata.online/apis/etsy/shops/reviews/list/) (`etsy.shops.reviews.list`): $0.0035 per call · about 20 reviews per page
- [Booking.com guest reviews](https://okdata.online/apis/booking/hotels/reviews/list/) (`booking.hotels.reviews.list`): $0.0035 per call · about 20 reviews per page
- [Glassdoor employee reviews](https://okdata.online/apis/glassdoor/companies/reviews/list/) (`glassdoor.companies.reviews.list`): $0.0035 per call · about 20 reviews per page
- [Indeed company reviews](https://okdata.online/apis/indeed/companies/reviews/list/) (`indeed.companies.reviews.list`): $0.0035 per call · about 20 reviews per page
- [Airbnb guest reviews](https://okdata.online/apis/airbnb/listings/reviews/list/) (`airbnb.listings.reviews.list`): $0.0035 per call · about 20 reviews per page
- [Product Hunt product reviews](https://okdata.online/apis/producthunt/products/reviews/list/) (`producthunt.products.reviews.list`): $0.0035 per call · about 20 reviews per page
- [Google Maps reviews](https://okdata.online/apis/google/maps/places/reviews/list/) (`google.maps.places.reviews.list`): $0.0035 per call · about 20 reviews per page
- [Google Play book reviews](https://okdata.online/apis/google_play/books/reviews/list/) (`google_play.list.book_reviews`): $0.035 per call · about 1000 reviews per page
- [Alibaba.com supplier reviews](https://okdata.online/apis/alibaba_intl/suppliers/reviews/list/) (`alibaba_intl.list.supplier_reviews`): $0.045 per call · about 20 reviews per page
- [Alibaba.com product reviews](https://okdata.online/apis/alibaba_intl/products/reviews/list/) (`alibaba_intl.list.product_reviews`): $0.016 per call · about 20 reviews per page
- [Maoyan short reviews of a film](https://okdata.online/apis/maoyan/movies/comments/list/) (`maoyan.list.movie_comments`): $0.035 per call · about 15 reviews per page
- [Pinduoduo product reviews](https://okdata.online/apis/pinduoduo/products/reviews/list/) (`pinduoduo.list.product_reviews`): $0.035 per call · about 10 reviews per page
- [Amazon seller feedback](https://okdata.online/apis/amazon/sellers/reviews/list/) (`amazon.list.seller_reviews`): $0.0035 per call · about 5 reviews per page
- [Tokopedia product reviews](https://okdata.online/apis/tokopedia/products/reviews/list/) (`tokopedia.list.product_reviews`): $0.012 per call · about 20 reviews per page
- [Trendyol product reviews](https://okdata.online/apis/trendyol/products/reviews/list/) (`trendyol.list.product_reviews`): $0.022 per call · about 30 reviews per page
- [Bilibili game reviews](https://okdata.online/apis/bilibili/games/reviews/list/) (`bilibili.list.game_reviews`): $0.0025 per call · about 10 reviews per page
- [Zhuanzhuan model buyer reviews](https://okdata.online/apis/zhuanzhuan/models/reviews/list/) (`zhuanzhuan.list.model_reviews`): $0.035 per call · about 23 reviews per page
- [Expedia hotel reviews](https://okdata.online/apis/expedia/hotels/reviews/list/) (`expedia.list.hotel_reviews`): $0.0035 per call · about 20 reviews per page
- [Reviews of a Trendyol store's products](https://okdata.online/apis/trendyol/shops/product_reviews/list/) (`trendyol.list.shop_product_reviews`): $0.007 per call · about 20 reviews per page
- [Bilibili anime reviews](https://okdata.online/apis/bilibili/bangumi/reviews/list/) (`bilibili.list.bangumi_reviews`): $0.005 per call · about 6 reviews per page
- [JD.com product reviews](https://okdata.online/apis/jd/products/reviews/list/) (`jd.list.product_reviews`): $0.035 per call · about 10 reviews per page
- [Weidian product reviews](https://okdata.online/apis/weidian/products/reviews/list/) (`weidian.list.product_reviews`): $0.045 per call · about 20 reviews per page
- [Reviews of a Tokopedia store's products](https://okdata.online/apis/tokopedia/shops/reviews/list/) (`tokopedia.list.shop_reviews`): $0.009 per call · about 20 reviews per page
- [eBay seller feedback](https://okdata.online/apis/ebay/sellers/reviews/list/) (`ebay.list.seller_reviews`): $0.0025 per call · about 25 reviews per page
- [Trendyol store service ratings](https://okdata.online/apis/trendyol/shops/reviews/list/) (`trendyol.list.shop_reviews`): $0.007 per call · about 20 reviews per page
- [Wildberries product reviews](https://okdata.online/apis/wildberries/products/reviews/list/) (`wildberries.list.product_reviews`): $0.012 per call · about 20 reviews per page
- [Facebook Page reviews](https://okdata.online/apis/facebook/pages/reviews/list/) (`facebook.list.page_reviews`): $0.0035 per call · about 20 reviews per page
- [Naver place reviews](https://okdata.online/apis/naver/places/reviews/list/) (`naver.list.place_reviews`): $0.0035 per call · about 50 reviews per page
- [Kuaishou product photo reviews](https://okdata.online/apis/kuaishou/products/reviews/list/) (`kuaishou.list.product_reviews`): $0.035 per call · about 10 reviews per page
- [Bilibili anime reviews, all of them](https://okdata.online/apis/bilibili/bangumi/reviews/all/list/) (`bilibili.list.all_bangumi_reviews`): $0.022 per call · about 20 reviews per page
- [Agoda hotel reviews](https://okdata.online/apis/agoda/hotels/reviews/list/) (`agoda.list.hotel_reviews`): $0.0025 per call · about 20 reviews per page
