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

## Endpoints that return a Review

- [TikTok Shop product reviews](https://okdata.online/apis/tiktok/shop/products/reviews/list/) (`tiktok.shop.products.reviews.list`): $0.004 per call · about 20 reviews per page
- [Xiaohongshu shop product reviews](https://okdata.online/apis/xiaohongshu/shop/products/reviews/list/) (`xiaohongshu.shop.products.reviews.list`): $0.02 per call · about 12 reviews per page
- [Amazon product reviews](https://okdata.online/apis/amazon/products/reviews/list/) (`amazon.products.reviews.list`): $0.015 per call · about 10 reviews per page
- [AliExpress product reviews](https://okdata.online/apis/aliexpress/products/reviews/list/) (`aliexpress.products.reviews.list`): $0.002 per call · about 20 reviews per page
- [Taobao product reviews](https://okdata.online/apis/taobao/products/reviews/list/) (`taobao.products.reviews.list`): $0.058 per call · about 20 reviews per page
- [1688 product reviews](https://okdata.online/apis/alibaba_1688/products/reviews/list/) (`alibaba_1688.products.reviews.list`): $0.029 per call · about 10 reviews per page
- [Douyin Shop product reviews](https://okdata.online/apis/douyin_shop/products/reviews/list/) (`douyin_shop.products.reviews.list`): $0.052 per call · about 20 reviews per page
- [Douban long reviews](https://okdata.online/apis/douban/titles/reviews/list/) (`douban.titles.reviews.list`): $0.029 per call · about 20 reviews per page
- [Douban review full text](https://okdata.online/apis/douban/reviews/get/) (`douban.reviews.get`): $0.029 per call
- [Douban short comments](https://okdata.online/apis/douban/titles/comments/list/) (`douban.titles.comments.list`): $0.029 per call · about 20 reviews per page
- [App Store reviews](https://okdata.online/apis/app_store/apps/reviews/list/) (`app_store.apps.reviews.list`): $0.001 per call · about 50 reviews per page
- [Shopee product reviews](https://okdata.online/apis/shopee/products/reviews/list/) (`shopee.products.reviews.list`): $0.027 per call · about 20 reviews per page
- [Trustpilot reviews](https://okdata.online/apis/trustpilot/companies/reviews/list/) (`trustpilot.companies.reviews.list`): $0.003 per call · about 20 reviews per page
- [G2 software reviews](https://okdata.online/apis/g2/products/reviews/list/) (`g2.products.reviews.list`): $0.003 per call · about 20 reviews per page
- [Capterra software reviews](https://okdata.online/apis/capterra/products/reviews/list/) (`capterra.products.reviews.list`): $0.003 per call · about 20 reviews per page
- [Yelp reviews](https://okdata.online/apis/yelp/places/reviews/list/) (`yelp.places.reviews.list`): $0.003 per call · about 10 reviews per page
- [Tripadvisor reviews](https://okdata.online/apis/tripadvisor/places/reviews/list/) (`tripadvisor.places.reviews.list`): $0.003 per call · about 20 reviews per page
- [Google Play reviews](https://okdata.online/apis/google_play/apps/reviews/list/) (`google_play.apps.reviews.list`): $0.003 per call · about 40 reviews per page
- [Walmart product reviews](https://okdata.online/apis/walmart/products/reviews/list/) (`walmart.products.reviews.list`): $0.003 per call · about 40 reviews per page
- [Etsy shop reviews](https://okdata.online/apis/etsy/shops/reviews/list/) (`etsy.shops.reviews.list`): $0.003 per call · about 20 reviews per page
- [Booking.com guest reviews](https://okdata.online/apis/booking/hotels/reviews/list/) (`booking.hotels.reviews.list`): $0.003 per call · about 20 reviews per page
- [Glassdoor employee reviews](https://okdata.online/apis/glassdoor/companies/reviews/list/) (`glassdoor.companies.reviews.list`): $0.003 per call · about 20 reviews per page
- [Indeed company reviews](https://okdata.online/apis/indeed/companies/reviews/list/) (`indeed.companies.reviews.list`): $0.003 per call · about 20 reviews per page
- [Airbnb guest reviews](https://okdata.online/apis/airbnb/listings/reviews/list/) (`airbnb.listings.reviews.list`): $0.003 per call · about 20 reviews per page
- [Product Hunt product reviews](https://okdata.online/apis/producthunt/products/reviews/list/) (`producthunt.products.reviews.list`): $0.003 per call · about 20 reviews per page
- [Google Maps reviews](https://okdata.online/apis/google/maps/places/reviews/list/) (`google.maps.places.reviews.list`): $0.003 per call · about 20 reviews per page
