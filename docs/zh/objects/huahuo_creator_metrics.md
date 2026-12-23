# HuahuoCreatorMetrics

> B 站 UP 主一段时间内的稿件表现，即花火商单平台给广告主看的数据：各项数量、热门和爆款比例，以及按内容分区、时长和终端的占比。

网页版：https://okdata.online/zh/docs/objects/huahuo_creator_metrics/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `creator_id` | string | UP 主的 B 站 UID（mid）。 |
| `window` | string | 数据覆盖的周期：近 180、90 或 30 天。 |
| `videos` | integer \| null | 这段时间发布的稿件数。 |
| `orders` | integer \| null | 这段时间完成的花火商单数。 |
| `hot_videos` | integer \| null | 花火算作热门的稿件数。 |
| `hot_rate` | number \| null | 热门稿件占稿件数的比例，0 到 1。 |
| `breakout_videos` | integer \| null | 花火算作爆款的稿件数。 |
| `breakout_rate` | number \| null | 爆款占稿件数的比例，0 到 1。 |
| `high_engagement_rate` | number \| null | 高互动稿件的占比，0 到 1。 |
| `weekly_picks` | integer \| null | 稿件上 B 站每周必看的次数。 |
| `ranking_entries` | integer \| null | 稿件上 B 站排行榜的次数。 |
| `categories` | NamedShare[] \| null | 各内容分区的稿件占比。 |
| `durations` | NamedShare[] \| null | 各时长段的稿件占比，按花火的分段（10min以上等）。 |
| `devices` | NamedShare[] \| null | 各终端的播放占比，花火原文：APP（手机客户端）、PC、OTT（电视）和 OTHER（其他）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### NamedShare

| 字段 | 类型 | 说明 |
|---|---|---|
| `name` | string | 占比对应的项目，平台原文：内容分区、时长段或终端。 |
| `share` | number \| null | 占比，0 到 1。 |

## 返回 HuahuoCreatorMetrics 的接口

- [B 站花火 UP 主稿件表现](https://okdata.online/zh/apis/bilibili/huahuo/creators/metrics/get/) (`bilibili.get.huahuo_creator_metrics`): $0.016/次
- [B 站花火 UP 主稿件高光](https://okdata.online/zh/apis/bilibili/huahuo/creators/highlights/get/) (`bilibili.get.huahuo_creator_highlights`): $0.016/次
