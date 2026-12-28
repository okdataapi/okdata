# ProductCategory

> 商城或店铺里的一个商品类目。

网页版：https://okdata.online/zh/docs/objects/product_category/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 类目 ID，按类目列商品的接口直接用它。 |
| `name` | string | 类目名称。 |
| `name_en` | string \| null | 英文名（有的话）。 |
| `parent_id` | string \| null | 上级类目；顶级为 null。 |
| `level` | integer \| null | 层级，顶级为 1。 |
| `has_children` | boolean \| null | 是否还有子类目。 |
| `products` | integer \| null | 类目下的商品数（店铺给出时）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 ProductCategory 的接口

- [1688 类目](https://okdata.online/zh/apis/alibaba_1688/categories/list/) (`alibaba_1688.categories.list`): $0.035/次 · 每页约 52 条结果
- [1688 店铺分类](https://okdata.online/zh/apis/alibaba_1688/shops/categories/list/) (`alibaba_1688.shops.categories.list`): $0.035/次 · 每页约 10 条结果
- [1688 珠峰榜类目](https://okdata.online/zh/apis/alibaba_1688/shops/rankings/categories/list/) (`alibaba_1688.list.shop_ranking_categories`): $0.007/次 · 每页约 340 条结果
- [1688 一件代发类目](https://okdata.online/zh/apis/alibaba_1688/dropship/categories/list/) (`alibaba_1688.list.dropship_categories`): $0.007/次 · 每页约 30 条结果
- [1688 企业采购商城类目](https://okdata.online/zh/apis/alibaba_1688/mall/categories/list/) (`alibaba_1688.list.mall_categories`): $0.007/次 · 每页约 173 条结果
- [1688 行家精选类目](https://okdata.online/zh/apis/alibaba_1688/expert/categories/list/) (`alibaba_1688.list.expert_choice_categories`): $0.007/次 · 每页约 1288 条结果
- [1688 严选类目](https://okdata.online/zh/apis/alibaba_1688/strict/categories/list/) (`alibaba_1688.list.strict_selection_categories`): $0.007/次 · 每页约 24 条结果
- [1688 金牌制造类目](https://okdata.online/zh/apis/alibaba_1688/factories/gold/categories/list/) (`alibaba_1688.list.gold_factory_categories`): $0.007/次 · 每页约 40 条结果
- [1688 工厂榜单目录](https://okdata.online/zh/apis/alibaba_1688/factories/rankings/categories/list/) (`alibaba_1688.list.factory_ranking_categories`): $0.007/次 · 每页约 28 条结果
- [1688 必采好店榜类目](https://okdata.online/zh/apis/alibaba_1688/shops/picks/categories/list/) (`alibaba_1688.list.must_buy_shop_categories`): $0.007/次 · 每页约 2322 条结果
- [京东商品类目](https://okdata.online/zh/apis/jd/categories/list/) (`jd.list.categories`): $0.007/次 · 每页约 233 条结果
- [TikTok Shop 类目](https://okdata.online/zh/apis/tiktok/shop/categories/list/) (`tiktok.shop.categories.list`): $0.0025/次 · 每页约 300 条结果
- [Walmart 类目](https://okdata.online/zh/apis/walmart/categories/list/) (`walmart.categories.list`): $0.0025/次 · 每页约 40 条结果
- [Pinterest 商品类目](https://okdata.online/zh/apis/pinterest/product_categories/list/) (`pinterest.list.product_categories`): $0.0025/次 · 每页约 400 条结果
- [Google Play 图书分类](https://okdata.online/zh/apis/google_play/books/categories/list/) (`google_play.list.book_categories`): $0.007/次 · 每页约 70 条结果
- [Pinterest 上升商品类目](https://okdata.online/zh/apis/pinterest/product_categories/trending/) (`pinterest.trending.product_categories`): $0.0025/次 · 每页约 60 条结果
- [阿里巴巴国际站类目](https://okdata.online/zh/apis/alibaba_intl/categories/list/) (`alibaba_intl.list.categories`): $0.007/次 · 每页约 50 条结果
- [拼多多频道栏目](https://okdata.online/zh/apis/pinduoduo/channels/list/) (`pinduoduo.list.channels`): $0.007/次 · 每页约 320 条结果
- [拼多多选品分类](https://okdata.online/zh/apis/pinduoduo/categories/selection/list/) (`pinduoduo.list.selection_categories`): $0.007/次 · 每页约 218 条结果
- [拼多多商品类目树](https://okdata.online/zh/apis/pinduoduo/categories/list/) (`pinduoduo.list.categories`): $0.007/次 · 每页约 588 条结果
- [Tokopedia 店铺货架](https://okdata.online/zh/apis/tokopedia/shops/showcases/list/) (`tokopedia.list.shop_showcases`): $0.007/次 · 每页约 40 条结果
- [Tokopedia 类目](https://okdata.online/zh/apis/tokopedia/categories/list/) (`tokopedia.list.categories`): $0.007/次 · 每页约 30 条结果
- [1688 定制货盘类目](https://okdata.online/zh/apis/alibaba_1688/custom/categories/list/) (`alibaba_1688.list.custom_made_categories`): $0.007/次 · 每页约 48 条结果
- [转转品类、品牌和机型](https://okdata.online/zh/apis/zhuanzhuan/categories/list/) (`zhuanzhuan.list.categories`): $0.007/次 · 每页约 100 条结果
- [亚马逊畅销榜类目](https://okdata.online/zh/apis/amazon/bestsellers/categories/list/) (`amazon.list.bestseller_categories`): $0.0025/次 · 每页约 40 条结果
- [Trendyol 类目](https://okdata.online/zh/apis/trendyol/categories/list/) (`trendyol.list.categories`): $0.007/次 · 每页约 19 条结果
