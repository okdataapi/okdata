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

- [Google 地图商户搜索](https://okdata.online/zh/apis/google/maps/places/search/) (`google.maps.places.search`): $0.007/次 · 每页约 20 条结果
- [Yelp 商家搜索](https://okdata.online/zh/apis/yelp/places/search/) (`yelp.places.search`): $0.0035/次 · 每页约 10 条结果
- [Tripadvisor 搜索](https://okdata.online/zh/apis/tripadvisor/places/search/) (`tripadvisor.places.search`): $0.0035/次 · 每页约 10 条结果
- [Tripadvisor 详情](https://okdata.online/zh/apis/tripadvisor/places/get/) (`tripadvisor.places.get`): $0.0035/次
- [Booking.com 酒店搜索](https://okdata.online/zh/apis/booking/hotels/search/) (`booking.hotels.search`): $0.0035/次 · 每页约 10 条结果
- [Booking.com 酒店详情](https://okdata.online/zh/apis/booking/hotels/get/) (`booking.hotels.get`): $0.0035/次
- [Airbnb 房源详情](https://okdata.online/zh/apis/airbnb/listings/get/) (`airbnb.listings.get`): $0.0035/次
- [Google 地图地点详情](https://okdata.online/zh/apis/google/maps/places/get/) (`google.maps.places.get`): $0.0035/次
- [Instagram 地点详情](https://okdata.online/zh/apis/instagram/locations/get/) (`instagram.get.location`): $0.0025/次
- [猫眼影片的放映影院](https://okdata.online/zh/apis/maoyan/movies/cinemas/list/) (`maoyan.list.movie_cinemas`): $0.06/次 · 每页约 100 条结果
- [猫眼城市影院列表](https://okdata.online/zh/apis/maoyan/cinemas/list/) (`maoyan.list.cinemas`): $0.06/次 · 每页约 100 条结果
- [猫眼影院场次和票价](https://okdata.online/zh/apis/maoyan/cinemas/get/) (`maoyan.get.cinema`): $0.035/次
- [大众点评店铺详情](https://okdata.online/zh/apis/dianping/shops/get/) (`dianping.get.shop`): $0.007/次
- [大众点评按店名找店铺](https://okdata.online/zh/apis/dianping/shops/search/) (`dianping.search.shops`): $0.06/次 · 每页约 5 条结果
- [大众点评必吃榜](https://okdata.online/zh/apis/dianping/must_eat/shops/list/) (`dianping.list.must_eat_shops`): $0.06/次 · 每页约 157 条结果
- [大众点评必玩榜](https://okdata.online/zh/apis/dianping/must_play/places/list/) (`dianping.list.must_play_places`): $0.06/次 · 每页约 101 条结果
- [大众点评必住榜](https://okdata.online/zh/apis/dianping/must_stay/hotels/list/) (`dianping.list.must_stay_hotels`): $0.06/次 · 每页约 47 条结果
- [大众点评热门榜](https://okdata.online/zh/apis/dianping/rankings/shops/list/) (`dianping.list.ranking_shops`): $0.06/次 · 每页约 18 条结果
- [美团店铺详情](https://okdata.online/zh/apis/meituan/shops/get/) (`meituan.get.shop`): $0.035/次
- [美团必吃榜](https://okdata.online/zh/apis/meituan/must_eat/shops/list/) (`meituan.list.must_eat_shops`): $0.06/次 · 每页约 85 条结果
- [美团必玩榜](https://okdata.online/zh/apis/meituan/must_play/places/list/) (`meituan.list.must_play_places`): $0.06/次 · 每页约 56 条结果
- [Instagram 国家下的城市](https://okdata.online/zh/apis/instagram/cities/list/) (`instagram.list.cities`): $0.0025/次 · 每页约 96 条结果
- [Instagram 城市里的地点](https://okdata.online/zh/apis/instagram/cities/locations/list/) (`instagram.list.city_locations`): $0.0025/次 · 每页约 96 条结果
- [Instagram 附近的地点](https://okdata.online/zh/apis/instagram/locations/related/) (`instagram.related.locations`): $0.0025/次 · 每页约 20 条结果
- [Instagram 地点搜索](https://okdata.online/zh/apis/instagram/locations/search/) (`instagram.search.locations`): $0.005/次 · 每页约 30 条结果
- [TikTok 地点搜索](https://okdata.online/zh/apis/tiktok/places/search/) (`tiktok.search.places`): $0.0025/次 · 每页约 20 条结果
- [Expedia 酒店搜索](https://okdata.online/zh/apis/expedia/hotels/search/) (`expedia.search.hotels`): $0.0035/次 · 每页约 24 条结果
- [Expedia 酒店详情](https://okdata.online/zh/apis/expedia/hotels/get/) (`expedia.get.hotel`): $0.0035/次
- [百度地图地点搜索](https://okdata.online/zh/apis/baidu/maps/places/search/) (`baidu.search.map_places`): $0.012/次 · 每页约 10 条结果
- [百度地图地点详情](https://okdata.online/zh/apis/baidu/maps/places/get/) (`baidu.get.map_place`): $0.022/次
- [Agoda 酒店搜索](https://okdata.online/zh/apis/agoda/hotels/search/) (`agoda.search.hotels`): $0.0025/次 · 每页约 20 条结果
- [高德地图地点搜索](https://okdata.online/zh/apis/amap/places/search/) (`amap.search.places`): $0.12/次 · 每页约 20 条结果
- [高德地图周边搜索](https://okdata.online/zh/apis/amap/places/search_nearby/) (`amap.search.nearby_places`): $0.12/次 · 每页约 20 条结果
