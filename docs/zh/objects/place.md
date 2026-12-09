# Place

> 地图或点评网站（Google 地图、Yelp、Tripadvisor）上的一家商户或地点：名称、类别、地址、电话、网站、评分、营业时间和坐标。只有公开信息。

网页版：https://okdata.online/zh/docs/objects/place/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 地点在平台上的 ID（Google 地图上是 Google 的地点 ID）。 |
| `name` | string | 商户名称。 |
| `url` | string \| null | 平台上的地点页。 |
| `category` | string \| null | 主类别，平台原文。 |
| `categories` | string[] \| null | 所有类别。 |
| `address` | string \| null | 地址。 |
| `phone` | string \| null | 商户电话。 |
| `website` | string \| null | 商户官网。 |
| `rating` | number \| null | 平均星级，1 到 5。 |
| `reviews` | integer \| null | 评价数。 |
| `price_level` | string \| null | 价位（如「$$」），平台显示的话。 |
| `latitude` | number \| null | 纬度。 |
| `longitude` | number \| null | 经度。 |
| `hours` | object \| null | 按星期的营业时间，Google 原文。 |
| `open_state` | string \| null | 抓取时是否营业，Google 原文。 |
| `description` | string \| null | 平台对该地点的简介。 |
| `thumbnail_url` | string \| null | 照片。 |
| `rank` | integer \| null | 在结果里的位置，从 1 开始。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 Place 的接口

- [Google 地图商户搜索](https://okdata.online/zh/apis/google/maps/places/search/) (`google.maps.places.search`): $0.005/次 · 每页约 20 条结果
- [Yelp 商家搜索](https://okdata.online/zh/apis/yelp/places/search/) (`yelp.places.search`): $0.003/次 · 每页约 10 条结果
- [Yelp 商家详情](https://okdata.online/zh/apis/yelp/places/get/) (`yelp.places.get`): $0.003/次
- [Tripadvisor 搜索](https://okdata.online/zh/apis/tripadvisor/places/search/) (`tripadvisor.places.search`): $0.003/次 · 每页约 10 条结果
- [Tripadvisor 详情](https://okdata.online/zh/apis/tripadvisor/places/get/) (`tripadvisor.places.get`): $0.003/次
- [Booking.com 酒店搜索](https://okdata.online/zh/apis/booking/hotels/search/) (`booking.hotels.search`): $0.003/次 · 每页约 10 条结果
- [Booking.com 酒店详情](https://okdata.online/zh/apis/booking/hotels/get/) (`booking.hotels.get`): $0.003/次
- [Airbnb 房源搜索](https://okdata.online/zh/apis/airbnb/listings/search/) (`airbnb.listings.search`): $0.003/次 · 每页约 20 条结果
- [Airbnb 房源详情](https://okdata.online/zh/apis/airbnb/listings/get/) (`airbnb.listings.get`): $0.003/次
- [Google 地图地点详情](https://okdata.online/zh/apis/google/maps/places/get/) (`google.maps.places.get`): $0.003/次
