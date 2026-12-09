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

- [1688 找工厂](https://okdata.online/zh/apis/alibaba_1688/factories/search/) (`alibaba_1688.factories.search`): $0.029/次 · 每页约 20 条结果
- [1688 供应商资料](https://okdata.online/zh/apis/alibaba_1688/shops/get/) (`alibaba_1688.shops.get`): $0.029/次
- [淘宝店铺信息](https://okdata.online/zh/apis/taobao/shops/get/) (`taobao.shops.get`): $0.086/次
- [Shopee 店铺资料](https://okdata.online/zh/apis/shopee/shops/get/) (`shopee.shops.get`): $0.0012/次
- [Trustpilot 企业评分](https://okdata.online/zh/apis/trustpilot/companies/get/) (`trustpilot.companies.get`): $0.003/次
- [Etsy 店铺资料](https://okdata.online/zh/apis/etsy/shops/get/) (`etsy.shops.get`): $0.003/次
- [Glassdoor 企业搜索](https://okdata.online/zh/apis/glassdoor/companies/search/) (`glassdoor.companies.search`): $0.003/次 · 每页约 10 条结果
- [Glassdoor 企业资料](https://okdata.online/zh/apis/glassdoor/companies/get/) (`glassdoor.companies.get`): $0.003/次
