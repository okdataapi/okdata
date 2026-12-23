# StayAvailability

> 住宿的某一晚，来自房源日历或房价列表：能否预订、最短和最长可住几晚，有显示时还有房型、价格和剩余房间数。

网页版：https://okdata.online/zh/docs/objects/stay_availability/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `place_id` | string | 房源或酒店：Airbnb 是房源 ID，Booking.com 是酒店 ID，与 airbnb.listings.get、booking.hotels.get 给出的一致。 |
| `date` | string | 这一晚的日期，YYYY-MM-DD，当地时间；房价列表里是住一晚的入住日。 |
| `room` | string \| null | 这一行报价的房型，用平台的叫法；整套预订的房源（Airbnb）为 null。 |
| `available` | boolean \| null | 这一晚能否预订。 |
| `price` | number \| null | 这一晚的价格，单位见 currency；未显示时为 null。 |
| `original_price` | number \| null | 有折扣时的折前价。 |
| `currency` | string \| null | ISO 4217 货币代码。 |
| `rooms_left` | integer \| null | 这个价格下该房型的剩余房间数（有显示时）。 |
| `min_nights` | integer \| null | 从这一晚起最少要住几晚。 |
| `max_nights` | integer \| null | 从这一晚起最多可住几晚。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 StayAvailability 的接口

- [Airbnb 房源可订日历](https://okdata.online/zh/apis/airbnb/listings/calendar/list/) (`airbnb.list.listing_calendar`): $0.0035/次 · 每页约 366 条结果
- [Booking.com 每晚房价](https://okdata.online/zh/apis/booking/hotels/prices/list/) (`booking.list.room_prices`): $0.0035/次 · 每页约 1200 条结果
