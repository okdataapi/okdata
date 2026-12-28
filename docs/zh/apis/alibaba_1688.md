# 1688 API

> 批发货源：商品、阶梯价、供应商、采购商评价、热搜词和搜索联想词。

网页版：https://okdata.online/zh/apis/alibaba_1688/

46 个接口，每次 $0.0035 到 $0.06。地区：中国大陆。不需要1688账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [1688 商品搜索](https://okdata.online/zh/apis/alibaba_1688/products/search/) | `alibaba_1688.products.search` | Product[] | $0.035/次 · 每页约 20 个商品 |
| [1688 商品详情](https://okdata.online/zh/apis/alibaba_1688/products/get/) | `alibaba_1688.products.get` | Product | $0.035/次 |
| [1688 商品评价](https://okdata.online/zh/apis/alibaba_1688/products/reviews/list/) | `alibaba_1688.products.reviews.list` | Review[] | $0.035/次 · 每页约 10 条评价 |
| [1688 店铺商品](https://okdata.online/zh/apis/alibaba_1688/shops/products/list/) | `alibaba_1688.shops.products.list` | Product[] | $0.035/次 · 每页约 20 个商品 |
| [1688 以图搜货](https://okdata.online/zh/apis/alibaba_1688/products/search_by_image/) | `alibaba_1688.products.search_by_image` | Product[] | $0.035/次 · 每页约 20 个商品 |
| [1688 跨境商品搜索](https://okdata.online/zh/apis/alibaba_1688/cross_border/products/search/) | `alibaba_1688.cross_border.products.search` | Product[] | $0.035/次 · 每页约 20 个商品 |
| [1688 跨境以图搜货](https://okdata.online/zh/apis/alibaba_1688/cross_border/products/search_by_image/) | `alibaba_1688.cross_border.products.search_by_image` | Product[] | $0.035/次 · 每页约 20 个商品 |
| [1688 找工厂](https://okdata.online/zh/apis/alibaba_1688/factories/search/) | `alibaba_1688.factories.search` | Shop[] | $0.035/次 · 每页约 20 条结果 |
| [1688 类目](https://okdata.online/zh/apis/alibaba_1688/categories/list/) | `alibaba_1688.categories.list` | ProductCategory[] | $0.035/次 · 每页约 52 条结果 |
| [1688 类目商品](https://okdata.online/zh/apis/alibaba_1688/categories/products/list/) | `alibaba_1688.categories.products.list` | Product[] | $0.035/次 · 每页约 20 个商品 |
| [1688 供应商资料](https://okdata.online/zh/apis/alibaba_1688/shops/get/) | `alibaba_1688.shops.get` | Shop | $0.035/次 |
| [1688 店铺分类](https://okdata.online/zh/apis/alibaba_1688/shops/categories/list/) | `alibaba_1688.shops.categories.list` | ProductCategory[] | $0.035/次 · 每页约 10 条结果 |
| [1688 运费](https://okdata.online/zh/apis/alibaba_1688/products/shipping/get/) | `alibaba_1688.products.shipping.get` | ShippingQuote | $0.035/次 |
| [1688 图片上传（以图搜货用）](https://okdata.online/zh/apis/alibaba_1688/images/upload/) | `alibaba_1688.images.upload` | ProductMedia | $0.035/次 |
| [1688 商品详情图](https://okdata.online/zh/apis/alibaba_1688/products/detail_images/get/) | `alibaba_1688.products.detail_images.get` | ProductMedia | $0.035/次 |
| [1688 珠峰榜商家排行](https://okdata.online/zh/apis/alibaba_1688/shops/rankings/list/) | `alibaba_1688.list.shop_rankings` | Shop[] | $0.06/次 · 每页约 50 条结果 |
| [1688 珠峰榜类目](https://okdata.online/zh/apis/alibaba_1688/shops/rankings/categories/list/) | `alibaba_1688.list.shop_ranking_categories` | ProductCategory[] | $0.007/次 · 每页约 340 条结果 |
| [1688 一件代发选品](https://okdata.online/zh/apis/alibaba_1688/dropship/products/search/) | `alibaba_1688.search.dropship_products` | Product[] | $0.06/次 · 每页约 50 个商品 |
| [1688 跨境选品](https://okdata.online/zh/apis/alibaba_1688/cross_border/products/list/) | `alibaba_1688.list.cross_border_products` | Product[] | $0.028/次 · 每页约 30 个商品 |
| [1688 跨境推荐](https://okdata.online/zh/apis/alibaba_1688/cross_border/recommendations/list/) | `alibaba_1688.list.cross_border_recommendations` | Product[] | $0.06/次 · 每页约 30 个商品 |
| [1688 一件代发筛选项](https://okdata.online/zh/apis/alibaba_1688/dropship/filters/list/) | `alibaba_1688.list.dropship_filters` | SearchFilter[] | $0.007/次 · 每页约 34 条结果 |
| [1688 一件代发类目](https://okdata.online/zh/apis/alibaba_1688/dropship/categories/list/) | `alibaba_1688.list.dropship_categories` | ProductCategory[] | $0.007/次 · 每页约 30 条结果 |
| [1688 批发选品](https://okdata.online/zh/apis/alibaba_1688/wholesale/products/search/) | `alibaba_1688.search.wholesale_products` | Product[] | $0.012/次 · 每页约 50 个商品 |
| [1688 企业采购商城类目](https://okdata.online/zh/apis/alibaba_1688/mall/categories/list/) | `alibaba_1688.list.mall_categories` | ProductCategory[] | $0.007/次 · 每页约 173 条结果 |
| [1688 企业采购商城商品](https://okdata.online/zh/apis/alibaba_1688/mall/products/list/) | `alibaba_1688.list.mall_products` | Product[] | $0.06/次 · 每页约 20 个商品 |
| [1688 行家精选类目](https://okdata.online/zh/apis/alibaba_1688/expert/categories/list/) | `alibaba_1688.list.expert_choice_categories` | ProductCategory[] | $0.007/次 · 每页约 1288 条结果 |
| [1688 行家精选](https://okdata.online/zh/apis/alibaba_1688/expert/products/list/) | `alibaba_1688.list.expert_choice_products` | Product[] | $0.06/次 · 每页约 10 个商品 |
| [1688 严选类目](https://okdata.online/zh/apis/alibaba_1688/strict/categories/list/) | `alibaba_1688.list.strict_selection_categories` | ProductCategory[] | $0.007/次 · 每页约 24 条结果 |
| [1688 严选](https://okdata.online/zh/apis/alibaba_1688/strict/products/list/) | `alibaba_1688.list.strict_selection_products` | Product[] | $0.06/次 · 每页约 50 个商品 |
| [1688 限时拿样](https://okdata.online/zh/apis/alibaba_1688/samples/products/list/) | `alibaba_1688.list.sample_offers` | Product[] | $0.06/次 · 每页约 10 个商品 |
| [1688 工厂档案](https://okdata.online/zh/apis/alibaba_1688/factories/get/) | `alibaba_1688.get.factory` | Shop | $0.0035/次 |
| [1688 工厂评价](https://okdata.online/zh/apis/alibaba_1688/factories/reviews/list/) | `alibaba_1688.list.factory_reviews` | Review[] | $0.035/次 · 每页约 10 条评价 |
| [1688 金牌制造工厂](https://okdata.online/zh/apis/alibaba_1688/factories/gold/list/) | `alibaba_1688.list.gold_factories` | Shop[] | $0.06/次 · 每页约 20 条结果 |
| [1688 金牌制造类目](https://okdata.online/zh/apis/alibaba_1688/factories/gold/categories/list/) | `alibaba_1688.list.gold_factory_categories` | ProductCategory[] | $0.007/次 · 每页约 40 条结果 |
| [1688 工厂排行榜](https://okdata.online/zh/apis/alibaba_1688/factories/rankings/list/) | `alibaba_1688.list.factory_rankings` | Shop[] | $0.06/次 · 每页约 20 条结果 |
| [1688 工厂榜单目录](https://okdata.online/zh/apis/alibaba_1688/factories/rankings/categories/list/) | `alibaba_1688.list.factory_ranking_categories` | ProductCategory[] | $0.007/次 · 每页约 28 条结果 |
| [1688 找工厂推荐](https://okdata.online/zh/apis/alibaba_1688/factories/recommended/list/) | `alibaba_1688.list.recommended_factories` | Shop[] | $0.06/次 · 每页约 20 条结果 |
| [1688 找工厂筛选项](https://okdata.online/zh/apis/alibaba_1688/factories/filters/list/) | `alibaba_1688.list.factory_filters` | SearchFilter[] | $0.007/次 · 每页约 450 条结果 |
| [1688 相似工厂](https://okdata.online/zh/apis/alibaba_1688/factories/similar/list/) | `alibaba_1688.related.factories` | Shop[] | $0.06/次 · 每页约 15 条结果 |
| [1688 必采好店榜](https://okdata.online/zh/apis/alibaba_1688/shops/picks/list/) | `alibaba_1688.list.must_buy_shops` | Shop[] | $0.06/次 · 每页约 12 条结果 |
| [1688 必采好店榜类目](https://okdata.online/zh/apis/alibaba_1688/shops/picks/categories/list/) | `alibaba_1688.list.must_buy_shop_categories` | ProductCategory[] | $0.007/次 · 每页约 2322 条结果 |
| [1688 商品评价概览](https://okdata.online/zh/apis/alibaba_1688/products/review_summary/get/) | `alibaba_1688.get.product_review_summary` | ReviewSummary | $0.0035/次 |
| [1688 定制货盘类目](https://okdata.online/zh/apis/alibaba_1688/custom/categories/list/) | `alibaba_1688.list.custom_made_categories` | ProductCategory[] | $0.007/次 · 每页约 48 条结果 |
| [1688 定制货盘](https://okdata.online/zh/apis/alibaba_1688/custom/products/list/) | `alibaba_1688.list.custom_made_products` | Product[] | $0.009/次 · 每页约 20 个商品 |
| [1688 热搜词](https://okdata.online/zh/apis/alibaba_1688/trends/list/) | `alibaba_1688.list.trends` | Trend[] | $0.007/次 · 每页约 10 条榜单 |
| [1688 搜索联想词](https://okdata.online/zh/apis/alibaba_1688/suggestions/list/) | `alibaba_1688.list.search_suggestions` | Trend[] | $0.012/次 · 每页约 14 条榜单 |

## 适合做什么

- 选品定价: `alibaba_1688.products.search`, `alibaba_1688.products.get`, `alibaba_1688.products.reviews.list`, `alibaba_1688.shops.products.list`, `alibaba_1688.products.search_by_image`, `alibaba_1688.cross_border.products.search`, `alibaba_1688.cross_border.products.search_by_image`, `alibaba_1688.factories.search`, `alibaba_1688.categories.list`, `alibaba_1688.categories.products.list`, `alibaba_1688.shops.get`, `alibaba_1688.products.shipping.get`, `alibaba_1688.images.upload`, `alibaba_1688.products.detail_images.get`, `alibaba_1688.list.shop_rankings`, `alibaba_1688.list.shop_ranking_categories`, `alibaba_1688.search.dropship_products`, `alibaba_1688.list.cross_border_products`, `alibaba_1688.list.cross_border_recommendations`, `alibaba_1688.list.dropship_filters`, `alibaba_1688.list.dropship_categories`, `alibaba_1688.search.wholesale_products`, `alibaba_1688.list.mall_categories`, `alibaba_1688.list.mall_products`, `alibaba_1688.list.expert_choice_categories`, `alibaba_1688.list.expert_choice_products`, `alibaba_1688.list.strict_selection_categories`, `alibaba_1688.list.strict_selection_products`, `alibaba_1688.list.sample_offers`, `alibaba_1688.get.factory`, `alibaba_1688.list.factory_reviews`, `alibaba_1688.list.gold_factories`, `alibaba_1688.list.gold_factory_categories`, `alibaba_1688.list.factory_rankings`, `alibaba_1688.list.factory_ranking_categories`, `alibaba_1688.list.recommended_factories`, `alibaba_1688.list.factory_filters`, `alibaba_1688.related.factories`, `alibaba_1688.list.must_buy_shops`, `alibaba_1688.list.must_buy_shop_categories`, `alibaba_1688.get.product_review_summary`, `alibaba_1688.list.custom_made_categories`, `alibaba_1688.list.custom_made_products`, `alibaba_1688.list.trends`, `alibaba_1688.list.search_suggestions`
- 竞品监控: `alibaba_1688.products.search`, `alibaba_1688.shops.products.list`, `alibaba_1688.shops.get`, `alibaba_1688.shops.categories.list`, `alibaba_1688.list.shop_rankings`, `alibaba_1688.get.factory`, `alibaba_1688.list.gold_factories`, `alibaba_1688.list.factory_rankings`, `alibaba_1688.list.recommended_factories`, `alibaba_1688.related.factories`, `alibaba_1688.list.must_buy_shops`
- 口碑分析: `alibaba_1688.products.reviews.list`, `alibaba_1688.list.factory_reviews`, `alibaba_1688.get.product_review_summary`
- 热点研究: `alibaba_1688.list.trends`, `alibaba_1688.list.search_suggestions`
