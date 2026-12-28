# ProductCategory

> A product category of a marketplace or a shop.

Canonical page: https://okdata.online/docs/objects/product_category/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | Category ID; give it to the endpoints that list a category. |
| `name` | string | Category name. |
| `name_en` | string \| null | English name, where given. |
| `parent_id` | string \| null | The parent category; null at the top. |
| `level` | integer \| null | Depth in the tree, 1 for the top. |
| `has_children` | boolean \| null | Whether it has sub-categories. |
| `products` | integer \| null | Products in it, where the shop counts them. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a ProductCategory

- [1688 categories](https://okdata.online/apis/alibaba_1688/categories/list/) (`alibaba_1688.categories.list`): $0.035 per call · about 52 results per page
- [1688 supplier categories](https://okdata.online/apis/alibaba_1688/shops/categories/list/) (`alibaba_1688.shops.categories.list`): $0.035 per call · about 10 results per page
- [1688 top seller ranking categories](https://okdata.online/apis/alibaba_1688/shops/rankings/categories/list/) (`alibaba_1688.list.shop_ranking_categories`): $0.007 per call · about 340 results per page
- [1688 dropshipping categories](https://okdata.online/apis/alibaba_1688/dropship/categories/list/) (`alibaba_1688.list.dropship_categories`): $0.007 per call · about 30 results per page
- [1688 procurement mall categories](https://okdata.online/apis/alibaba_1688/mall/categories/list/) (`alibaba_1688.list.mall_categories`): $0.007 per call · about 173 results per page
- [1688 expert choice categories](https://okdata.online/apis/alibaba_1688/expert/categories/list/) (`alibaba_1688.list.expert_choice_categories`): $0.007 per call · about 1288 results per page
- [1688 strict selection categories](https://okdata.online/apis/alibaba_1688/strict/categories/list/) (`alibaba_1688.list.strict_selection_categories`): $0.007 per call · about 24 results per page
- [1688 gold manufacturer categories](https://okdata.online/apis/alibaba_1688/factories/gold/categories/list/) (`alibaba_1688.list.gold_factory_categories`): $0.007 per call · about 40 results per page
- [1688 factory ranking list](https://okdata.online/apis/alibaba_1688/factories/rankings/categories/list/) (`alibaba_1688.list.factory_ranking_categories`): $0.007 per call · about 28 results per page
- [1688 must-buy shop categories](https://okdata.online/apis/alibaba_1688/shops/picks/categories/list/) (`alibaba_1688.list.must_buy_shop_categories`): $0.007 per call · about 2322 results per page
- [JD.com categories](https://okdata.online/apis/jd/categories/list/) (`jd.list.categories`): $0.007 per call · about 233 results per page
- [TikTok Shop categories](https://okdata.online/apis/tiktok/shop/categories/list/) (`tiktok.shop.categories.list`): $0.0025 per call · about 300 results per page
- [Walmart categories](https://okdata.online/apis/walmart/categories/list/) (`walmart.categories.list`): $0.0025 per call · about 40 results per page
- [Pinterest product categories](https://okdata.online/apis/pinterest/product_categories/list/) (`pinterest.list.product_categories`): $0.0025 per call · about 400 results per page
- [Google Play book categories](https://okdata.online/apis/google_play/books/categories/list/) (`google_play.list.book_categories`): $0.007 per call · about 70 results per page
- [Pinterest trending product categories](https://okdata.online/apis/pinterest/product_categories/trending/) (`pinterest.trending.product_categories`): $0.0025 per call · about 60 results per page
- [Alibaba.com categories](https://okdata.online/apis/alibaba_intl/categories/list/) (`alibaba_intl.list.categories`): $0.007 per call · about 50 results per page
- [Pinduoduo channel sections](https://okdata.online/apis/pinduoduo/channels/list/) (`pinduoduo.list.channels`): $0.007 per call · about 320 results per page
- [Pinduoduo selection categories](https://okdata.online/apis/pinduoduo/categories/selection/list/) (`pinduoduo.list.selection_categories`): $0.007 per call · about 218 results per page
- [Pinduoduo category tree](https://okdata.online/apis/pinduoduo/categories/list/) (`pinduoduo.list.categories`): $0.007 per call · about 588 results per page
- [Tokopedia store shelves](https://okdata.online/apis/tokopedia/shops/showcases/list/) (`tokopedia.list.shop_showcases`): $0.007 per call · about 40 results per page
- [Tokopedia categories](https://okdata.online/apis/tokopedia/categories/list/) (`tokopedia.list.categories`): $0.007 per call · about 30 results per page
- [1688 custom-made categories](https://okdata.online/apis/alibaba_1688/custom/categories/list/) (`alibaba_1688.list.custom_made_categories`): $0.007 per call · about 48 results per page
- [Zhuanzhuan categories, brands and models](https://okdata.online/apis/zhuanzhuan/categories/list/) (`zhuanzhuan.list.categories`): $0.007 per call · about 100 results per page
- [Amazon Best Sellers categories](https://okdata.online/apis/amazon/bestsellers/categories/list/) (`amazon.list.bestseller_categories`): $0.0025 per call · about 40 results per page
- [Trendyol categories](https://okdata.online/apis/trendyol/categories/list/) (`trendyol.list.categories`): $0.007 per call · about 19 results per page
