# XingtuCreatorCommerce

> 星图达人的商业表现：视频的种草效果（看后搜、A3 人群增长），或接单记录（信用分、回复率、订单数）。每个端点只填自己那部分。

网页版：https://okdata.online/zh/docs/objects/xingtu_creator_commerce/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `creator_id` | string | 星图达人 ID。 |
| `updated_at` | string \| null | 星图最近一次更新这些数据的时间。 |
| `sponsored` | XingtuSeedingFigures \| null | 通过星图下单的视频（星图视频）的种草数据；这段时间没有时为 null。 |
| `personal` | XingtuSeedingFigures \| null | 达人自己发布的视频（个人视频）的种草数据；这段时间没有时为 null。 |
| `credit_score` | integer \| null | 达人在星图的信用分，满分 100。 |
| `reply_rate` | number \| null | 这段时间达人回复广告主消息的比例，0 到 1。 |
| `orders` | integer \| null | 这段时间达人接的订单数。 |
| `orders_in_progress` | integer \| null | 当前进行中的订单数。 |
| `max_orders_in_progress` | integer \| null | 这段时间同时进行中订单数的最大值。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### XingtuSeedingFigures

| 字段 | 类型 | 说明 |
|---|---|---|
| `searches_after_view_range` | string \| null | 单条视频平均看后搜次数的区间，平台原文。 |
| `searches_after_view_percentile` | number \| null | 看后搜次数超过的同类达人比例，0 到 1。 |
| `search_after_view_rate_range` | string \| null | 单条视频平均看后搜率的区间，平台原文。 |
| `search_after_view_rate_percentile` | number \| null | 看后搜率超过的同类达人比例，0 到 1。 |
| `search_word_click_rate_range` | string \| null | 视频搜索词点击率的区间，平台原文。 |
| `a3_growth_range` | string \| null | 单条视频平均新增 A3 人群（种草人群）数的区间，平台原文。 |
| `a3_growth_percentile` | number \| null | A3 人群增长超过的同类达人比例，0 到 1。 |

## 返回 XingtuCreatorCommerce 的接口

- [抖音星图达人种草数据](https://okdata.online/zh/apis/douyin/xingtu/creators/seeding/get/) (`douyin.get.xingtu_creator_seeding`): $0.045/次
- [抖音星图达人合作记录](https://okdata.online/zh/apis/douyin/xingtu/creators/cooperation/get/) (`douyin.get.xingtu_creator_cooperation`): $0.045/次
