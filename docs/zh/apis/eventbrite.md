# Eventbrite API

> 活动票务平台：某个城市的热门主办方、主办方主页（办过多少场活动、粉丝数），以及它的活动（日期、场地和售票状态）。

网页版：https://okdata.online/zh/apis/eventbrite/

3 个接口，每次 $0.0035 到 $0.035。地区：海外。不需要Eventbrite账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Eventbrite 城市热门主办方](https://okdata.online/zh/apis/eventbrite/organizers/trending/) | `eventbrite.trending.organizers` | Account[] | $0.035/次 · 每页约 8 个账号 |
| [Eventbrite 主办方主页](https://okdata.online/zh/apis/eventbrite/organizers/get/) | `eventbrite.get.organizer` | Account | $0.005/次 |
| [Eventbrite 主办方的活动](https://okdata.online/zh/apis/eventbrite/organizers/events/list/) | `eventbrite.list.organizer_events` | Event[] | $0.0035/次 · 每页约 50 条结果 |

## 适合做什么

- 竞品监控: `eventbrite.trending.organizers`, `eventbrite.get.organizer`, `eventbrite.list.organizer_events`
- 找博主: `eventbrite.trending.organizers`
- 内容调研: `eventbrite.list.organizer_events`
