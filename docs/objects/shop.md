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

- [1688 factory search](https://okdata.online/apis/alibaba_1688/factories/search/) (`alibaba_1688.factories.search`): $0.029 per call · about 20 results per page
- [1688 supplier profile](https://okdata.online/apis/alibaba_1688/shops/get/) (`alibaba_1688.shops.get`): $0.029 per call
- [Taobao shop profile](https://okdata.online/apis/taobao/shops/get/) (`taobao.shops.get`): $0.086 per call
- [Shopee shop profile](https://okdata.online/apis/shopee/shops/get/) (`shopee.shops.get`): $0.0012 per call
- [Trustpilot company profile](https://okdata.online/apis/trustpilot/companies/get/) (`trustpilot.companies.get`): $0.003 per call
- [Etsy shop profile](https://okdata.online/apis/etsy/shops/get/) (`etsy.shops.get`): $0.003 per call
- [Glassdoor company search](https://okdata.online/apis/glassdoor/companies/search/) (`glassdoor.companies.search`): $0.003 per call · about 10 results per page
- [Glassdoor company profile](https://okdata.online/apis/glassdoor/companies/get/) (`glassdoor.companies.get`): $0.003 per call
