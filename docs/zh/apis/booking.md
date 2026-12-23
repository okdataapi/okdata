# Booking.com 缤客 API

> 全球酒店和住宿：按城市搜索、带各分项住客评分的住宿详情，以及住客点评。

网页版：https://okdata.online/zh/apis/booking/

4 个接口，每次 $0.0035。地区：海外。不需要Booking.com 缤客账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Booking.com 酒店搜索](https://okdata.online/zh/apis/booking/hotels/search/) | `booking.hotels.search` | Place[] | $0.0035/次 · 每页约 10 条结果 |
| [Booking.com 酒店详情](https://okdata.online/zh/apis/booking/hotels/get/) | `booking.hotels.get` | Place | $0.0035/次 |
| [Booking.com 住客点评](https://okdata.online/zh/apis/booking/hotels/reviews/list/) | `booking.hotels.reviews.list` | Review[] | $0.0035/次 · 每页约 20 条评价 |
| [Booking.com 每晚房价](https://okdata.online/zh/apis/booking/hotels/prices/list/) | `booking.list.room_prices` | StayAvailability[] | $0.0035/次 · 每页约 1200 条结果 |

## 适合做什么

- 竞品监控: `booking.hotels.search`, `booking.hotels.get`, `booking.hotels.reviews.list`, `booking.list.room_prices`
- 口碑分析: `booking.hotels.search`, `booking.hotels.reviews.list`
