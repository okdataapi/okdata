# Property

> 房产网站上的一套房子：地址、状态、价格、卧室和卫生间数、面积、建成年份、估价和上次成交。

网页版：https://okdata.online/zh/docs/objects/property/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 房子在该网站上的 ID：Realtor.com 的 property id，Zillow 的 zpid。 |
| `url` | string \| null | 房子在该网站上的页面。 |
| `address` | string \| null | 街道地址，有单元号的带上单元号。 |
| `city` | string \| null | 城市。 |
| `state` | string \| null | 美国州的两位代码。 |
| `postal_code` | string \| null | 邮编。 |
| `status` | string \| null | 状态：for_sale（在售）、sold（已售）、for_rent（出租）等，用网站的说法，小写。 |
| `price` | number \| null | 网站显示的价格：挂牌价，已售的为成交价。 |
| `currency` | string \| null | 价格的货币，ISO 4217 代码。 |
| `type` | string \| null | 房屋类型：single_family（独栋）、condos（公寓）、townhomes（联排）等，用网站的说法，小写。 |
| `beds` | number \| null | 卧室数。 |
| `baths` | number \| null | 卫生间数。 |
| `area_sqft` | number \| null | 室内面积，平方英尺。 |
| `lot_sqft` | number \| null | 土地面积，平方英尺。 |
| `year_built` | integer \| null | 建成年份。 |
| `listed_at` | string \| null | 挂牌时间，ISO 8601，UTC（有的话）。 |
| `sold_at` | string \| null | 上次成交时间，ISO 8601，UTC（有的话）。 |
| `sold_price` | number \| null | 上次成交价（有的话）。 |
| `estimate` | number \| null | 网站对房子价值的估价（Zillow 的 Zestimate，有的话）。 |
| `rent_estimate` | number \| null | 网站估算的月租金（有的话）。 |
| `tax_assessed_value` | number \| null | 房产税的评估价值（有的话）。 |
| `days_on_market` | integer \| null | 在该网站上挂了多少天，按网站的算法。 |
| `broker` | string \| null | 挂牌的经纪公司（有的话）；不含经纪人个人。 |
| `image_url` | string \| null | 房子的一张照片（有的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 Property 的接口

- [Realtor.com 房源搜索](https://okdata.online/zh/apis/realtor/properties/search/) (`realtor.search.properties`): $0.0035/次 · 每页约 20 条结果
- [Realtor.com 房源详情](https://okdata.online/zh/apis/realtor/properties/get/) (`realtor.get.property`): $0.0035/次
- [Zillow 房源搜索](https://okdata.online/zh/apis/zillow/properties/search/) (`zillow.search.properties`): $0.0035/次 · 每页约 20 条结果
- [Zillow 房源详情](https://okdata.online/zh/apis/zillow/properties/get/) (`zillow.get.property`): $0.0035/次
