# ReviewSummary

> A product's reviews summed up as its marketplace shows them: how many, the average score, how many are positive or negative, how many carry photos or videos, and the tags buyers' reviews are summed up with.

Canonical page: https://okdata.online/docs/objects/review_summary/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `product_id` | string | The product: the offer ID on 1688, the SKU ID on JD.com, the product ID on Xiaohongshu. |
| `url` | string \| null | The product page. |
| `reviews` | integer \| null | Reviews in all, as the marketplace counts them. Where it only gives a rounded figure (JD.com writes 200万+), the figure without the plus: at least that many. |
| `rating` | number \| null | The average score, out of rating_max. |
| `rating_max` | number \| null | The top score. |
| `positive` | integer \| null | Reviews the marketplace counts as positive. |
| `positive_rate` | number \| null | The share of reviews that are positive, from 0 to 1, as the marketplace works it out. |
| `negative` | integer \| null | Reviews the marketplace counts as negative. |
| `with_images` | integer \| null | Reviews with photos. |
| `with_videos` | integer \| null | Reviews with videos. |
| `score_counts` | object \| null | Reviews by score, from 1 to rating_max, where the marketplace gives them. |
| `tags` | object \| null | The tags the marketplace sums reviews up with, and how many reviews carry each. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a ReviewSummary

- [G2 product comparison](https://okdata.online/apis/g2/products/comparison/list/) (`g2.list.product_comparison`): $0.0035 per call · about 3 results per page
- [Shopee review counts by variant](https://okdata.online/apis/shopee/products/reviews/variants/list/) (`shopee.list.review_counts_by_variant`): $0.075 per call · about 200 results per page
- [Tokopedia product rating breakdown](https://okdata.online/apis/tokopedia/products/review_summary/get/) (`tokopedia.get.product_review_summary`): $0.007 per call
- [Bilibili game rating](https://okdata.online/apis/bilibili/games/review_summary/get/) (`bilibili.get.game_review_summary`): $0.0025 per call
- [1688 product review summary](https://okdata.online/apis/alibaba_1688/products/review_summary/get/) (`alibaba_1688.get.product_review_summary`): $0.0035 per call
- [JD.com product review summary](https://okdata.online/apis/jd/products/review_summary/get/) (`jd.get.product_review_summary`): $0.035 per call
- [Xiaohongshu shop product review summary](https://okdata.online/apis/xiaohongshu/shop/products/review_summary/get/) (`xiaohongshu.get.shop_product_review_summary`): $0.022 per call
- [Amazon product review summary](https://okdata.online/apis/amazon/products/review_summary/get/) (`amazon.get.product_review_summary`): $0.035 per call
- [AliExpress product review summary](https://okdata.online/apis/aliexpress/products/review_summary/get/) (`aliexpress.get.product_review_summary`): $0.0035 per call
- [Walmart product review summary](https://okdata.online/apis/walmart/products/review_summary/get/) (`walmart.get.product_review_summary`): $0.0035 per call
