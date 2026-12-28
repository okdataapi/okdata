# Shop

> A shop or supplier as its marketplace shows it: name, location, followers and ratings.

Canonical page: https://okdata.online/docs/objects/shop/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | Shop or supplier ID: the seller ID on Taobao, the member ID (b2b-…) on 1688. |
| `url` | string \| null | Shop page. |
| `name` | string | Shop or company name. |
| `logo_url` | string \| null | Shop logo. |
| `location` | string \| null | Where it is, as the marketplace shows it. |
| `followers` | integer \| null | People who follow or saved the shop. |
| `ratings` | object \| null | The marketplace's ratings for the shop, by the name it shows, as numbers (5.0, 4.7). |
| `tags` | string[] \| null | Labels the marketplace puts on the shop: factory, flagship, years on the platform, services. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a Shop

- [TikTok Shop seller ID from a store link](https://okdata.online/apis/tiktok/shop/sellers/resolve/) (`tiktok.resolve.shop_seller`): $0.0025 per call
- [1688 factory search](https://okdata.online/apis/alibaba_1688/factories/search/) (`alibaba_1688.factories.search`): $0.035 per call · about 20 results per page
- [1688 supplier profile](https://okdata.online/apis/alibaba_1688/shops/get/) (`alibaba_1688.shops.get`): $0.035 per call
- [Taobao shop profile](https://okdata.online/apis/taobao/shops/get/) (`taobao.shops.get`): $0.095 per call
- [1688 top seller rankings](https://okdata.online/apis/alibaba_1688/shops/rankings/list/) (`alibaba_1688.list.shop_rankings`): $0.06 per call · about 50 results per page
- [1688 factory profile](https://okdata.online/apis/alibaba_1688/factories/get/) (`alibaba_1688.get.factory`): $0.0035 per call
- [1688 gold manufacturers](https://okdata.online/apis/alibaba_1688/factories/gold/list/) (`alibaba_1688.list.gold_factories`): $0.06 per call · about 20 results per page
- [1688 factory rankings](https://okdata.online/apis/alibaba_1688/factories/rankings/list/) (`alibaba_1688.list.factory_rankings`): $0.06 per call · about 20 results per page
- [1688 recommended factories](https://okdata.online/apis/alibaba_1688/factories/recommended/list/) (`alibaba_1688.list.recommended_factories`): $0.06 per call · about 20 results per page
- [1688 similar factories](https://okdata.online/apis/alibaba_1688/factories/similar/list/) (`alibaba_1688.related.factories`): $0.06 per call · about 15 results per page
- [1688 must-buy shops](https://okdata.online/apis/alibaba_1688/shops/picks/list/) (`alibaba_1688.list.must_buy_shops`): $0.06 per call · about 12 results per page
- [Shopee shop profile](https://okdata.online/apis/shopee/shops/get/) (`shopee.shops.get`): $0.0025 per call
- [Trustpilot company profile](https://okdata.online/apis/trustpilot/companies/get/) (`trustpilot.companies.get`): $0.0035 per call
- [Etsy shop profile](https://okdata.online/apis/etsy/shops/get/) (`etsy.shops.get`): $0.0035 per call
- [Glassdoor company search](https://okdata.online/apis/glassdoor/companies/search/) (`glassdoor.companies.search`): $0.0035 per call · about 10 results per page
- [Glassdoor company profile](https://okdata.online/apis/glassdoor/companies/get/) (`glassdoor.companies.get`): $0.0035 per call
- [Pinterest merchant status](https://okdata.online/apis/pinterest/merchants/get/) (`pinterest.get.merchant`): $0.012 per call
- [Alibaba.com supplier search](https://okdata.online/apis/alibaba_intl/suppliers/search/) (`alibaba_intl.search.suppliers`): $0.035 per call · about 20 results per page
- [Alibaba.com top suppliers in a category](https://okdata.online/apis/alibaba_intl/suppliers/top/list/) (`alibaba_intl.list.top_suppliers`): $0.06 per call · about 20 results per page
- [Alibaba.com supplier profile](https://okdata.online/apis/alibaba_intl/suppliers/get/) (`alibaba_intl.get.supplier`): $0.0025 per call
- [Pinduoduo shop details](https://okdata.online/apis/pinduoduo/shops/get/) (`pinduoduo.get.shop`): $0.012 per call
- [Amazon creator storefront](https://okdata.online/apis/amazon/creators/storefront/get/) (`amazon.get.creator_storefront`): $0.005 per call
- [eBay seller profile](https://okdata.online/apis/ebay/sellers/get/) (`ebay.get.seller`): $0.0025 per call
- [Tokopedia store profile](https://okdata.online/apis/tokopedia/shops/get/) (`tokopedia.get.shop`): $0.0035 per call
- [Tokopedia store ratings](https://okdata.online/apis/tokopedia/shops/ratings/get/) (`tokopedia.get.shop_ratings`): $0.0035 per call
- [Trendyol store profile](https://okdata.online/apis/trendyol/shops/get/) (`trendyol.get.shop`): $0.009 per call
- [JD.com shop](https://okdata.online/apis/jd/shops/get/) (`jd.get.shop`): $0.005 per call
- [Weidian shop](https://okdata.online/apis/weidian/shops/get/) (`weidian.get.shop`): $0.012 per call
- [Amazon seller profile](https://okdata.online/apis/amazon/sellers/get/) (`amazon.get.seller`): $0.0025 per call
- [AliExpress store ratings](https://okdata.online/apis/aliexpress/shops/get/) (`aliexpress.get.shop`): $0.0035 per call
- [Walmart seller profile](https://okdata.online/apis/walmart/sellers/get/) (`walmart.get.seller`): $0.005 per call
- [Tokopedia store search](https://okdata.online/apis/tokopedia/shops/search/) (`tokopedia.search.shops`): $0.005 per call · about 10 results per page
- [Kuaishou shop profile](https://okdata.online/apis/kuaishou/shops/get/) (`kuaishou.get.shop`): $0.012 per call
- [Shopee official shops (Shopee Mall)](https://okdata.online/apis/shopee/shops/official/list/) (`shopee.list.official_shops`): $0.06 per call · about 100 results per page
