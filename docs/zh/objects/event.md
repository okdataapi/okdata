# Event

> 社交平台上的一场公开活动：时间、地点、主办方、响应人数和封面图。

网页版：https://okdata.online/zh/docs/objects/event/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 活动 ID，facebook.get.event 直接用它。 |
| `url` | string | 活动页面地址。 |
| `name` | string | 活动名称。 |
| `description` | string \| null | 主办方写的介绍；列表里没带时为 null。 |
| `starts_at` | string \| null | 开始时间，ISO 8601，UTC；平台只给日期时为 null（日期在 ext.start_date）。 |
| `ends_at` | string \| null | 结束时间，ISO 8601，UTC（活动写了结束时间的话）。 |
| `place_name` | string \| null | 举办地点，平台上写的场地名称。 |
| `address` | string \| null | 场地地址（有的话）。 |
| `city` | string \| null | 场地所在城市（有的话）。 |
| `online` | boolean \| null | 是否线上活动。 |
| `canceled` | boolean \| null | 主办方是否已取消。 |
| `host` | AccountRef \| null | 主办方：活动列出的第一个主办方。 |
| `going` | integer \| null | 要去的人数（有显示的话）。 |
| `interested` | integer \| null | 感兴趣的人数（有显示的话）。 |
| `responded` | integer \| null | 要去和感兴趣的人数合计，以活动页面的统计为准。 |
| `image_url` | string \| null | 活动封面图。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### AccountRef

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 平台上的账号 ID。 |
| `username` | string \| null | 用户名（平台有的话）。 |
| `name` | string \| null | 昵称。 |
| `avatar_url` | string \| null | 头像图片地址。 |
| `followers` | integer \| null | 抓取时的粉丝数。 |
| `verified` | boolean \| null | 平台是否显示认证标识。 |

## 返回 Event 的接口

- [Facebook 活动详情](https://okdata.online/zh/apis/facebook/events/get/) (`facebook.get.event`): $0.0025/次
- [Facebook 活动搜索](https://okdata.online/zh/apis/facebook/events/search/) (`facebook.search.events`): $0.0025/次 · 每页约 10 条结果
- [Facebook 主页活动](https://okdata.online/zh/apis/facebook/pages/events/list/) (`facebook.list.page_events`): $0.0025/次 · 每页约 8 条结果
- [抖音创作者活动](https://okdata.online/zh/apis/douyin/creator/campaigns/list/) (`douyin.list.creator_campaigns`): $0.0025/次 · 每页约 15 条结果
- [抖音创作者活动详情](https://okdata.online/zh/apis/douyin/creator/campaigns/get/) (`douyin.get.creator_campaign`): $0.0025/次
- [抖音热点日历](https://okdata.online/zh/apis/douyin/hot_calendar/list/) (`douyin.list.hot_calendar`): $0.0025/次 · 每页约 20 条结果
- [抖音热点日历详情](https://okdata.online/zh/apis/douyin/hot_calendar/get/) (`douyin.get.hot_calendar_event`): $0.0025/次
- [Eventbrite 主办方的活动](https://okdata.online/zh/apis/eventbrite/organizers/events/list/) (`eventbrite.list.organizer_events`): $0.0035/次 · 每页约 50 条结果
- [B站会员购演出和展览](https://okdata.online/zh/apis/bilibili/events/list/) (`bilibili.list.events`): $0.028/次 · 每页约 16 条结果
- [B站会员购活动场次和票档](https://okdata.online/zh/apis/bilibili/events/get/) (`bilibili.get.event`): $0.0025/次
