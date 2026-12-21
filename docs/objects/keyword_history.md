# KeywordHistory

> A keyword's index on a platform's trend tool, day by day.

Canonical page: https://okdata.online/docs/objects/keyword_history/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `keyword` | string | The keyword. |
| `points` | KeywordPoint[] | One entry a day, oldest first. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### KeywordPoint

| Field | Type | Description |
|---|---|---|
| `date` | string | The day: a calendar day in China time (UTC+8), written as 00:00 UTC of that date. |
| `search_index` | integer \| null | That day's search index: the platform's measure of search interest, not a count of searches; null for a day the index has not published yet. |
| `composite_index` | integer \| null | That day's composite index: the platform's measure of attention to content about the keyword, not a count; null for a day the index has not published yet. |
| `notes` | integer \| null | Posts about the keyword that day. |
| `impressions` | integer \| null | Times those posts were shown that day. |
| `views` | integer \| null | Times those posts were read that day. |
| `engagements` | integer \| null | Interactions with those posts that day. |

## Endpoints that return a KeywordHistory

- [Douyin index: keyword trends](https://okdata.online/apis/douyin/index/keywords/history/) (`douyin.history.index_keyword`): $0.007 per call · about 1 results per page
- [Xiaohongshu PGY keyword search index](https://okdata.online/apis/xiaohongshu/pgy/keywords/history/) (`xiaohongshu.history.pgy_keyword`): $0.045 per call
- [WeChat Index](https://okdata.online/apis/wechat/index/keywords/history/) (`wechat.history.index_keyword`): $0.19 per call · about 1 results per page
- [Baidu Index: keyword search index](https://okdata.online/apis/baidu/index/keywords/history/) (`baidu.index.keywords.history`): $0.075 per call
- [Pinterest product category trend](https://okdata.online/apis/pinterest/product_categories/history/) (`pinterest.history.product_category`): $0.007 per call
- [Pinterest related searches' trend](https://okdata.online/apis/pinterest/keywords/related/history/) (`pinterest.history.related_keywords`): $0.0025 per call · about 5 results per page
