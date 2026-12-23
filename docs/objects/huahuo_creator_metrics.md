# HuahuoCreatorMetrics

> How a Bilibili creator's videos did over a period, as the Huahuo marketplace shows advertisers: counts, hit rates, and shares by content area, length and device.

Canonical page: https://okdata.online/docs/objects/huahuo_creator_metrics/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `creator_id` | string | The Bilibili UID (mid) of the creator. |
| `window` | string | The period the figures cover: the last 180, 90 or 30 days. |
| `videos` | integer \| null | Videos published in the period. |
| `orders` | integer \| null | Huahuo orders (商单) the creator delivered in the period. |
| `hot_videos` | integer \| null | Videos Huahuo counts as hot. |
| `hot_rate` | number \| null | Hot videos as a share of the videos, 0 to 1. |
| `breakout_videos` | integer \| null | Videos Huahuo counts as breakout hits (爆款). |
| `breakout_rate` | number \| null | Breakout hits as a share of the videos, 0 to 1. |
| `high_engagement_rate` | number \| null | The share of videos with high engagement, 0 to 1. |
| `weekly_picks` | integer \| null | Times the creator's videos made Bilibili's weekly must-watch list (每周必看). |
| `ranking_entries` | integer \| null | Times the creator's videos made Bilibili's rankings (排行榜). |
| `categories` | NamedShare[] \| null | The share of the videos in each content area (分区). |
| `durations` | NamedShare[] \| null | The share of the videos in each length band, in Huahuo's bands (10min以上 and so on). |
| `devices` | NamedShare[] \| null | The share of views on each device, in Huahuo's words: APP (the phone app), PC, OTT (TV) and OTHER. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### NamedShare

| Field | Type | Description |
|---|---|---|
| `name` | string | What the share is of, in the platform's words: a content area, a length band or a device. |
| `share` | number \| null | The share, 0 to 1. |

## Endpoints that return a HuahuoCreatorMetrics

- [Bilibili Huahuo creator video figures](https://okdata.online/apis/bilibili/huahuo/creators/metrics/get/) (`bilibili.get.huahuo_creator_metrics`): $0.016 per call
- [Bilibili Huahuo creator hit rates](https://okdata.online/apis/bilibili/huahuo/creators/highlights/get/) (`bilibili.get.huahuo_creator_highlights`): $0.016 per call
