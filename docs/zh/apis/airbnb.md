# Airbnb 爱彼迎 API

> 全球短租住宿：带评分、可住人数和设施的房源详情，以及房客评价。不含房东和房客个人信息。

网页版：https://okdata.online/zh/apis/airbnb/

3 个接口，每次 $0.0035。地区：海外。不需要Airbnb 爱彼迎账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Airbnb 房源详情](https://okdata.online/zh/apis/airbnb/listings/get/) | `airbnb.listings.get` | Place | $0.0035/次 |
| [Airbnb 房客评价](https://okdata.online/zh/apis/airbnb/listings/reviews/list/) | `airbnb.listings.reviews.list` | Review[] | $0.0035/次 · 每页约 20 条评价 |
| [Airbnb 房源可订日历](https://okdata.online/zh/apis/airbnb/listings/calendar/list/) | `airbnb.list.listing_calendar` | StayAvailability[] | $0.0035/次 · 每页约 366 条结果 |

## 适合做什么

- 竞品监控: `airbnb.listings.get`, `airbnb.listings.reviews.list`, `airbnb.list.listing_calendar`
- 口碑分析: `airbnb.listings.reviews.list`
- 热点研究: `airbnb.list.listing_calendar`
