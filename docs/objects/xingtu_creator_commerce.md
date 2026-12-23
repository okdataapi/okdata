# XingtuCreatorCommerce

> How a Xingtu creator does in paid work: how its videos seed interest (searches after viewing, A3 growth), or its record on orders (credit score, reply rate, orders). Each endpoint fills its own part.

Canonical page: https://okdata.online/docs/objects/xingtu_creator_commerce/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `creator_id` | string | Xingtu creator ID. |
| `updated_at` | string \| null | When Xingtu last updated these figures. |
| `sponsored` | XingtuSeedingFigures \| null | Seeding figures of the videos ordered through Xingtu (星图视频); null when Xingtu has none for the period. |
| `personal` | XingtuSeedingFigures \| null | Seeding figures of the creator's own videos (个人视频); null when Xingtu has none for the period. |
| `credit_score` | integer \| null | The creator's credit score on Xingtu (信用分), out of 100. |
| `reply_rate` | number \| null | Share of advertisers' messages the creator replied to in the period, 0 to 1. |
| `orders` | integer \| null | Orders the creator took in the period. |
| `orders_in_progress` | integer \| null | Orders in progress now. |
| `max_orders_in_progress` | integer \| null | The most orders the creator had in progress at once in the period. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### XingtuSeedingFigures

| Field | Type | Description |
|---|---|---|
| `searches_after_view_range` | string \| null | Band of the average searches viewers made after watching a video (看后搜), in the platform's words. |
| `searches_after_view_percentile` | number \| null | Share of comparable creators this one beats on searches after viewing, 0 to 1. |
| `search_after_view_rate_range` | string \| null | Band of the average share of viewers who searched after watching, in the platform's words. |
| `search_after_view_rate_percentile` | number \| null | Share of comparable creators this one beats on the search-after-viewing rate, 0 to 1. |
| `search_word_click_rate_range` | string \| null | Band of the click rate of the search words shown with the videos, in the platform's words. |
| `a3_growth_range` | string \| null | Band of the average number of people a video adds to Xingtu's A3 group (people seeded with interest, 种草人群), in the platform's words. |
| `a3_growth_percentile` | number \| null | Share of comparable creators this one beats on A3 growth, 0 to 1. |

## Endpoints that return a XingtuCreatorCommerce

- [Douyin Xingtu creator seeding](https://okdata.online/apis/douyin/xingtu/creators/seeding/get/) (`douyin.get.xingtu_creator_seeding`): $0.045 per call
- [Douyin Xingtu creator order record](https://okdata.online/apis/douyin/xingtu/creators/cooperation/get/) (`douyin.get.xingtu_creator_cooperation`): $0.045 per call
