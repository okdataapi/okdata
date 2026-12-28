# Shop

> 商城里的一个店铺或供应商：名称、所在地、关注数和评分。

网页版：https://okdata.online/zh/docs/objects/shop/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 店铺或供应商 ID：淘宝是卖家 ID，1688 是会员 ID（b2b-…）。 |
| `url` | string \| null | 店铺页面。 |
| `name` | string | 店铺名或公司名。 |
| `logo_url` | string \| null | 店铺 logo。 |
| `location` | string \| null | 所在地，以商城显示为准。 |
| `followers` | integer \| null | 关注或收藏店铺的人数。 |
| `ratings` | object \| null | 商城给店铺的各项评分，按显示的名称，数值（5.0、4.7）。 |
| `tags` | string[] \| null | 商城给店铺的标签：工厂、旗舰店、入驻年限、服务等。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 Shop 的接口

- [TikTok Shop 店铺链接转店铺 ID](https://okdata.online/zh/apis/tiktok/shop/sellers/resolve/) (`tiktok.resolve.shop_seller`): $0.0025/次
- [1688 找工厂](https://okdata.online/zh/apis/alibaba_1688/factories/search/) (`alibaba_1688.factories.search`): $0.035/次 · 每页约 20 条结果
- [1688 供应商资料](https://okdata.online/zh/apis/alibaba_1688/shops/get/) (`alibaba_1688.shops.get`): $0.035/次
- [淘宝店铺信息](https://okdata.online/zh/apis/taobao/shops/get/) (`taobao.shops.get`): $0.095/次
- [1688 珠峰榜商家排行](https://okdata.online/zh/apis/alibaba_1688/shops/rankings/list/) (`alibaba_1688.list.shop_rankings`): $0.06/次 · 每页约 50 条结果
- [1688 工厂档案](https://okdata.online/zh/apis/alibaba_1688/factories/get/) (`alibaba_1688.get.factory`): $0.0035/次
- [1688 金牌制造工厂](https://okdata.online/zh/apis/alibaba_1688/factories/gold/list/) (`alibaba_1688.list.gold_factories`): $0.06/次 · 每页约 20 条结果
- [1688 工厂排行榜](https://okdata.online/zh/apis/alibaba_1688/factories/rankings/list/) (`alibaba_1688.list.factory_rankings`): $0.06/次 · 每页约 20 条结果
- [1688 找工厂推荐](https://okdata.online/zh/apis/alibaba_1688/factories/recommended/list/) (`alibaba_1688.list.recommended_factories`): $0.06/次 · 每页约 20 条结果
- [1688 相似工厂](https://okdata.online/zh/apis/alibaba_1688/factories/similar/list/) (`alibaba_1688.related.factories`): $0.06/次 · 每页约 15 条结果
- [1688 必采好店榜](https://okdata.online/zh/apis/alibaba_1688/shops/picks/list/) (`alibaba_1688.list.must_buy_shops`): $0.06/次 · 每页约 12 条结果
- [Shopee 店铺资料](https://okdata.online/zh/apis/shopee/shops/get/) (`shopee.shops.get`): $0.0025/次
- [Trustpilot 企业评分](https://okdata.online/zh/apis/trustpilot/companies/get/) (`trustpilot.companies.get`): $0.0035/次
- [Etsy 店铺资料](https://okdata.online/zh/apis/etsy/shops/get/) (`etsy.shops.get`): $0.0035/次
- [Glassdoor 企业搜索](https://okdata.online/zh/apis/glassdoor/companies/search/) (`glassdoor.companies.search`): $0.0035/次 · 每页约 10 条结果
- [Glassdoor 企业资料](https://okdata.online/zh/apis/glassdoor/companies/get/) (`glassdoor.companies.get`): $0.0035/次
- [Pinterest 商家认证](https://okdata.online/zh/apis/pinterest/merchants/get/) (`pinterest.get.merchant`): $0.012/次
- [阿里巴巴国际站供应商搜索](https://okdata.online/zh/apis/alibaba_intl/suppliers/search/) (`alibaba_intl.search.suppliers`): $0.035/次 · 每页约 20 条结果
- [阿里巴巴国际站类目供应商排行](https://okdata.online/zh/apis/alibaba_intl/suppliers/top/list/) (`alibaba_intl.list.top_suppliers`): $0.06/次 · 每页约 20 条结果
- [阿里巴巴国际站供应商详情](https://okdata.online/zh/apis/alibaba_intl/suppliers/get/) (`alibaba_intl.get.supplier`): $0.0025/次
- [拼多多店铺详情](https://okdata.online/zh/apis/pinduoduo/shops/get/) (`pinduoduo.get.shop`): $0.012/次
- [亚马逊达人店铺](https://okdata.online/zh/apis/amazon/creators/storefront/get/) (`amazon.get.creator_storefront`): $0.005/次
- [eBay 卖家资料](https://okdata.online/zh/apis/ebay/sellers/get/) (`ebay.get.seller`): $0.0025/次
- [Tokopedia 店铺资料](https://okdata.online/zh/apis/tokopedia/shops/get/) (`tokopedia.get.shop`): $0.0035/次
- [Tokopedia 店铺评分](https://okdata.online/zh/apis/tokopedia/shops/ratings/get/) (`tokopedia.get.shop_ratings`): $0.0035/次
- [Trendyol 店铺资料](https://okdata.online/zh/apis/trendyol/shops/get/) (`trendyol.get.shop`): $0.009/次
- [京东店铺信息](https://okdata.online/zh/apis/jd/shops/get/) (`jd.get.shop`): $0.005/次
- [微店店铺资料](https://okdata.online/zh/apis/weidian/shops/get/) (`weidian.get.shop`): $0.012/次
- [亚马逊卖家资料](https://okdata.online/zh/apis/amazon/sellers/get/) (`amazon.get.seller`): $0.0025/次
- [速卖通店铺评分](https://okdata.online/zh/apis/aliexpress/shops/get/) (`aliexpress.get.shop`): $0.0035/次
- [Walmart 卖家资料](https://okdata.online/zh/apis/walmart/sellers/get/) (`walmart.get.seller`): $0.005/次
- [Tokopedia 店铺搜索](https://okdata.online/zh/apis/tokopedia/shops/search/) (`tokopedia.search.shops`): $0.005/次 · 每页约 10 条结果
- [快手小店店铺资料](https://okdata.online/zh/apis/kuaishou/shops/get/) (`kuaishou.get.shop`): $0.012/次
- [Shopee 官方店名录（Shopee Mall）](https://okdata.online/zh/apis/shopee/shops/official/list/) (`shopee.list.official_shops`): $0.06/次 · 每页约 100 条结果
