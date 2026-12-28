# ReviewSummary

> 商城对一个商品评价的汇总：评价数、平均分、好评和差评数、带图和带视频的评价数，以及概括评价的标签。

网页版：https://okdata.online/zh/docs/objects/review_summary/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `product_id` | string | 商品 ID：1688 是商品（offer）ID，京东是 SKU ID，小红书是商品 ID。 |
| `url` | string \| null | 商品页面。 |
| `reviews` | integer \| null | 评价总数，以商城的统计为准。商城只给约数时（京东写“200万+”），取去掉加号后的数，即至少这么多。 |
| `rating` | number \| null | 平均分，满分见 rating_max。 |
| `rating_max` | number \| null | 满分。 |
| `positive` | integer \| null | 商城算作好评的评价数。 |
| `positive_rate` | number \| null | 好评率，0 到 1，以商城算出的为准。 |
| `negative` | integer \| null | 商城算作差评的评价数。 |
| `with_images` | integer \| null | 带图的评价数。 |
| `with_videos` | integer \| null | 带视频的评价数。 |
| `score_counts` | object \| null | 各分数的评价数，从 1 分到满分（商城给出时）。 |
| `tags` | object \| null | 商城概括评价用的标签，以及各有多少条评价带这个标签。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 ReviewSummary 的接口

- [G2 产品对比](https://okdata.online/zh/apis/g2/products/comparison/list/) (`g2.list.product_comparison`): $0.0035/次 · 每页约 3 条结果
- [Shopee 各规格评价数](https://okdata.online/zh/apis/shopee/products/reviews/variants/list/) (`shopee.list.review_counts_by_variant`): $0.075/次 · 每页约 200 条结果
- [Tokopedia 商品评分分布](https://okdata.online/zh/apis/tokopedia/products/review_summary/get/) (`tokopedia.get.product_review_summary`): $0.007/次
- [B 站游戏评分](https://okdata.online/zh/apis/bilibili/games/review_summary/get/) (`bilibili.get.game_review_summary`): $0.0025/次
- [1688 商品评价概览](https://okdata.online/zh/apis/alibaba_1688/products/review_summary/get/) (`alibaba_1688.get.product_review_summary`): $0.0035/次
- [京东商品评价概览](https://okdata.online/zh/apis/jd/products/review_summary/get/) (`jd.get.product_review_summary`): $0.035/次
- [小红书商城商品评价概览](https://okdata.online/zh/apis/xiaohongshu/shop/products/review_summary/get/) (`xiaohongshu.get.shop_product_review_summary`): $0.022/次
- [亚马逊商品评价概览](https://okdata.online/zh/apis/amazon/products/review_summary/get/) (`amazon.get.product_review_summary`): $0.035/次
- [速卖通商品评价概览](https://okdata.online/zh/apis/aliexpress/products/review_summary/get/) (`aliexpress.get.product_review_summary`): $0.0035/次
- [Walmart 商品评价概览](https://okdata.online/zh/apis/walmart/products/review_summary/get/) (`walmart.get.product_review_summary`): $0.0035/次
