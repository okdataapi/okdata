# XingtuCreatorLinks

> How many users a Xingtu creator is connected to, in Xingtu's four tiers or by the videos they came through.

Canonical page: https://okdata.online/docs/objects/xingtu_creator_links/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `creator_id` | string | Xingtu creator ID. |
| `type` | string \| null | Xingtu's label for the kind of reach the creator has, in its words (传播, 种草 and so on). |
| `users` | integer \| null | Connected users in total, Xingtu's four tiers together. |
| `rank_share` | number \| null | How far from the top of comparable creators the total is, 0 to 1 (0.05 is the top 5%). |
| `tiers` | LinkTier[] \| null | Xingtu's four tiers of connected users, 1 to 4 as Xingtu numbers them. |
| `sources` | LinkSource[] \| null | Where the connected users came from: the creator's own videos (个人) or the videos ordered through Xingtu (星图), each by content category. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### LinkTier

| Field | Type | Description |
|---|---|---|
| `tier` | integer | The tier, 1 to 4, numbered as Xingtu numbers it. |
| `users` | integer \| null | Connected users in the tier. |
| `share` | number \| null | The tier's share of all connected users, 0 to 1. |
| `industry_median` | integer \| null | The median of this tier among creators in the same industry. |

### LinkSource

| Field | Type | Description |
|---|---|---|
| `name` | string | The source, in the platform's words: 个人 for the creator's own videos, 星图 for videos ordered through Xingtu. |
| `users` | integer \| null | Connected users who came through this source. |
| `categories` | LinkCategory[] | The content categories they came through, top categories and their subcategories. |

## Endpoints that return a XingtuCreatorLinks

- [Douyin Xingtu creator connected users](https://okdata.online/apis/douyin/xingtu/creators/links/get/) (`douyin.get.xingtu_creator_links`): $0.045 per call
- [Douyin Xingtu creator connected-user sources](https://okdata.online/apis/douyin/xingtu/creators/link_sources/get/) (`douyin.get.xingtu_creator_link_sources`): $0.045 per call
