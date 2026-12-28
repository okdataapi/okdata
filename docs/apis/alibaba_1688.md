# 1688 API

> China's wholesale marketplace: offers, tiered prices, suppliers, buyer reviews, trending searches and search suggestions.

Canonical page: https://okdata.online/apis/alibaba_1688/

46 endpoints, $0.0035 to $0.06 per call. Region: Mainland China. No 1688 login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [1688 product search](https://okdata.online/apis/alibaba_1688/products/search/) | `alibaba_1688.products.search` | Product[] | $0.035 per call · about 20 products per page |
| [1688 product details](https://okdata.online/apis/alibaba_1688/products/get/) | `alibaba_1688.products.get` | Product | $0.035 per call |
| [1688 product reviews](https://okdata.online/apis/alibaba_1688/products/reviews/list/) | `alibaba_1688.products.reviews.list` | Review[] | $0.035 per call · about 10 reviews per page |
| [1688 supplier products](https://okdata.online/apis/alibaba_1688/shops/products/list/) | `alibaba_1688.shops.products.list` | Product[] | $0.035 per call · about 20 products per page |
| [1688 image search](https://okdata.online/apis/alibaba_1688/products/search_by_image/) | `alibaba_1688.products.search_by_image` | Product[] | $0.035 per call · about 20 products per page |
| [1688 cross-border product search](https://okdata.online/apis/alibaba_1688/cross_border/products/search/) | `alibaba_1688.cross_border.products.search` | Product[] | $0.035 per call · about 20 products per page |
| [1688 cross-border image search](https://okdata.online/apis/alibaba_1688/cross_border/products/search_by_image/) | `alibaba_1688.cross_border.products.search_by_image` | Product[] | $0.035 per call · about 20 products per page |
| [1688 factory search](https://okdata.online/apis/alibaba_1688/factories/search/) | `alibaba_1688.factories.search` | Shop[] | $0.035 per call · about 20 results per page |
| [1688 categories](https://okdata.online/apis/alibaba_1688/categories/list/) | `alibaba_1688.categories.list` | ProductCategory[] | $0.035 per call · about 52 results per page |
| [1688 category products](https://okdata.online/apis/alibaba_1688/categories/products/list/) | `alibaba_1688.categories.products.list` | Product[] | $0.035 per call · about 20 products per page |
| [1688 supplier profile](https://okdata.online/apis/alibaba_1688/shops/get/) | `alibaba_1688.shops.get` | Shop | $0.035 per call |
| [1688 supplier categories](https://okdata.online/apis/alibaba_1688/shops/categories/list/) | `alibaba_1688.shops.categories.list` | ProductCategory[] | $0.035 per call · about 10 results per page |
| [1688 shipping fee](https://okdata.online/apis/alibaba_1688/products/shipping/get/) | `alibaba_1688.products.shipping.get` | ShippingQuote | $0.035 per call |
| [1688 image upload (for image search)](https://okdata.online/apis/alibaba_1688/images/upload/) | `alibaba_1688.images.upload` | ProductMedia | $0.035 per call |
| [1688 product detail images](https://okdata.online/apis/alibaba_1688/products/detail_images/get/) | `alibaba_1688.products.detail_images.get` | ProductMedia | $0.035 per call |
| [1688 top seller rankings](https://okdata.online/apis/alibaba_1688/shops/rankings/list/) | `alibaba_1688.list.shop_rankings` | Shop[] | $0.06 per call · about 50 results per page |
| [1688 top seller ranking categories](https://okdata.online/apis/alibaba_1688/shops/rankings/categories/list/) | `alibaba_1688.list.shop_ranking_categories` | ProductCategory[] | $0.007 per call · about 340 results per page |
| [1688 dropshipping picks](https://okdata.online/apis/alibaba_1688/dropship/products/search/) | `alibaba_1688.search.dropship_products` | Product[] | $0.06 per call · about 50 products per page |
| [1688 cross-border picks](https://okdata.online/apis/alibaba_1688/cross_border/products/list/) | `alibaba_1688.list.cross_border_products` | Product[] | $0.028 per call · about 30 products per page |
| [1688 cross-border feed](https://okdata.online/apis/alibaba_1688/cross_border/recommendations/list/) | `alibaba_1688.list.cross_border_recommendations` | Product[] | $0.06 per call · about 30 products per page |
| [1688 dropshipping filters](https://okdata.online/apis/alibaba_1688/dropship/filters/list/) | `alibaba_1688.list.dropship_filters` | SearchFilter[] | $0.007 per call · about 34 results per page |
| [1688 dropshipping categories](https://okdata.online/apis/alibaba_1688/dropship/categories/list/) | `alibaba_1688.list.dropship_categories` | ProductCategory[] | $0.007 per call · about 30 results per page |
| [1688 wholesale picks](https://okdata.online/apis/alibaba_1688/wholesale/products/search/) | `alibaba_1688.search.wholesale_products` | Product[] | $0.012 per call · about 50 products per page |
| [1688 procurement mall categories](https://okdata.online/apis/alibaba_1688/mall/categories/list/) | `alibaba_1688.list.mall_categories` | ProductCategory[] | $0.007 per call · about 173 results per page |
| [1688 procurement mall products](https://okdata.online/apis/alibaba_1688/mall/products/list/) | `alibaba_1688.list.mall_products` | Product[] | $0.06 per call · about 20 products per page |
| [1688 expert choice categories](https://okdata.online/apis/alibaba_1688/expert/categories/list/) | `alibaba_1688.list.expert_choice_categories` | ProductCategory[] | $0.007 per call · about 1288 results per page |
| [1688 expert choice](https://okdata.online/apis/alibaba_1688/expert/products/list/) | `alibaba_1688.list.expert_choice_products` | Product[] | $0.06 per call · about 10 products per page |
| [1688 strict selection categories](https://okdata.online/apis/alibaba_1688/strict/categories/list/) | `alibaba_1688.list.strict_selection_categories` | ProductCategory[] | $0.007 per call · about 24 results per page |
| [1688 strict selection](https://okdata.online/apis/alibaba_1688/strict/products/list/) | `alibaba_1688.list.strict_selection_products` | Product[] | $0.06 per call · about 50 products per page |
| [1688 flash sample deals](https://okdata.online/apis/alibaba_1688/samples/products/list/) | `alibaba_1688.list.sample_offers` | Product[] | $0.06 per call · about 10 products per page |
| [1688 factory profile](https://okdata.online/apis/alibaba_1688/factories/get/) | `alibaba_1688.get.factory` | Shop | $0.0035 per call |
| [1688 factory reviews](https://okdata.online/apis/alibaba_1688/factories/reviews/list/) | `alibaba_1688.list.factory_reviews` | Review[] | $0.035 per call · about 10 reviews per page |
| [1688 gold manufacturers](https://okdata.online/apis/alibaba_1688/factories/gold/list/) | `alibaba_1688.list.gold_factories` | Shop[] | $0.06 per call · about 20 results per page |
| [1688 gold manufacturer categories](https://okdata.online/apis/alibaba_1688/factories/gold/categories/list/) | `alibaba_1688.list.gold_factory_categories` | ProductCategory[] | $0.007 per call · about 40 results per page |
| [1688 factory rankings](https://okdata.online/apis/alibaba_1688/factories/rankings/list/) | `alibaba_1688.list.factory_rankings` | Shop[] | $0.06 per call · about 20 results per page |
| [1688 factory ranking list](https://okdata.online/apis/alibaba_1688/factories/rankings/categories/list/) | `alibaba_1688.list.factory_ranking_categories` | ProductCategory[] | $0.007 per call · about 28 results per page |
| [1688 recommended factories](https://okdata.online/apis/alibaba_1688/factories/recommended/list/) | `alibaba_1688.list.recommended_factories` | Shop[] | $0.06 per call · about 20 results per page |
| [1688 factory filters](https://okdata.online/apis/alibaba_1688/factories/filters/list/) | `alibaba_1688.list.factory_filters` | SearchFilter[] | $0.007 per call · about 450 results per page |
| [1688 similar factories](https://okdata.online/apis/alibaba_1688/factories/similar/list/) | `alibaba_1688.related.factories` | Shop[] | $0.06 per call · about 15 results per page |
| [1688 must-buy shops](https://okdata.online/apis/alibaba_1688/shops/picks/list/) | `alibaba_1688.list.must_buy_shops` | Shop[] | $0.06 per call · about 12 results per page |
| [1688 must-buy shop categories](https://okdata.online/apis/alibaba_1688/shops/picks/categories/list/) | `alibaba_1688.list.must_buy_shop_categories` | ProductCategory[] | $0.007 per call · about 2322 results per page |
| [1688 product review summary](https://okdata.online/apis/alibaba_1688/products/review_summary/get/) | `alibaba_1688.get.product_review_summary` | ReviewSummary | $0.0035 per call |
| [1688 custom-made categories](https://okdata.online/apis/alibaba_1688/custom/categories/list/) | `alibaba_1688.list.custom_made_categories` | ProductCategory[] | $0.007 per call · about 48 results per page |
| [1688 custom-made goods](https://okdata.online/apis/alibaba_1688/custom/products/list/) | `alibaba_1688.list.custom_made_products` | Product[] | $0.009 per call · about 20 products per page |
| [1688 trending searches](https://okdata.online/apis/alibaba_1688/trends/list/) | `alibaba_1688.list.trends` | Trend[] | $0.007 per call · about 10 board entries per page |
| [1688 search suggestions](https://okdata.online/apis/alibaba_1688/suggestions/list/) | `alibaba_1688.list.search_suggestions` | Trend[] | $0.012 per call · about 14 board entries per page |

## Good for

- Product research: `alibaba_1688.products.search`, `alibaba_1688.products.get`, `alibaba_1688.products.reviews.list`, `alibaba_1688.shops.products.list`, `alibaba_1688.products.search_by_image`, `alibaba_1688.cross_border.products.search`, `alibaba_1688.cross_border.products.search_by_image`, `alibaba_1688.factories.search`, `alibaba_1688.categories.list`, `alibaba_1688.categories.products.list`, `alibaba_1688.shops.get`, `alibaba_1688.products.shipping.get`, `alibaba_1688.images.upload`, `alibaba_1688.products.detail_images.get`, `alibaba_1688.list.shop_rankings`, `alibaba_1688.list.shop_ranking_categories`, `alibaba_1688.search.dropship_products`, `alibaba_1688.list.cross_border_products`, `alibaba_1688.list.cross_border_recommendations`, `alibaba_1688.list.dropship_filters`, `alibaba_1688.list.dropship_categories`, `alibaba_1688.search.wholesale_products`, `alibaba_1688.list.mall_categories`, `alibaba_1688.list.mall_products`, `alibaba_1688.list.expert_choice_categories`, `alibaba_1688.list.expert_choice_products`, `alibaba_1688.list.strict_selection_categories`, `alibaba_1688.list.strict_selection_products`, `alibaba_1688.list.sample_offers`, `alibaba_1688.get.factory`, `alibaba_1688.list.factory_reviews`, `alibaba_1688.list.gold_factories`, `alibaba_1688.list.gold_factory_categories`, `alibaba_1688.list.factory_rankings`, `alibaba_1688.list.factory_ranking_categories`, `alibaba_1688.list.recommended_factories`, `alibaba_1688.list.factory_filters`, `alibaba_1688.related.factories`, `alibaba_1688.list.must_buy_shops`, `alibaba_1688.list.must_buy_shop_categories`, `alibaba_1688.get.product_review_summary`, `alibaba_1688.list.custom_made_categories`, `alibaba_1688.list.custom_made_products`, `alibaba_1688.list.trends`, `alibaba_1688.list.search_suggestions`
- Competitor monitoring: `alibaba_1688.products.search`, `alibaba_1688.shops.products.list`, `alibaba_1688.shops.get`, `alibaba_1688.shops.categories.list`, `alibaba_1688.list.shop_rankings`, `alibaba_1688.get.factory`, `alibaba_1688.list.gold_factories`, `alibaba_1688.list.factory_rankings`, `alibaba_1688.list.recommended_factories`, `alibaba_1688.related.factories`, `alibaba_1688.list.must_buy_shops`
- Word of mouth: `alibaba_1688.products.reviews.list`, `alibaba_1688.list.factory_reviews`, `alibaba_1688.get.product_review_summary`
- Trend research: `alibaba_1688.list.trends`, `alibaba_1688.list.search_suggestions`
