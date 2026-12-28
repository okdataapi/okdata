# KeywordRelated

> A keyword related to the one asked about, how it is related and how big it is.

Canonical page: https://okdata.online/docs/objects/keyword_related/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `keyword` | string | The related keyword. |
| `related_to` | string | The keyword asked about. |
| `relation` | string \| null | How it relates: searched together (query), appears together in content (posts), searched before (prior) or after (after), or suggested as you type (suggestion). |
| `rank` | integer \| null | Position among the keywords of the same relation, from 1. |
| `relevance` | number \| null | How closely it is related, 0 to 1. |
| `search_index` | integer \| null | Its search index (the platform's measure, not a count); null where the platform gives none. |
| `composite_index` | integer \| null | Its composite index (the platform's measure of attention, not a count). |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a KeywordRelated

- [Douyin search suggestions](https://okdata.online/apis/douyin/keywords/related/) (`douyin.related.keywords`): $0.022 per call · about 10 results per page
- [Douyin index: related keywords](https://okdata.online/apis/douyin/index/keywords/related/) (`douyin.related.index_keywords`): $0.0025 per call · about 170 results per page
- [Xiaohongshu search suggestions](https://okdata.online/apis/xiaohongshu/keywords/related/) (`xiaohongshu.related.keywords`): $0.022 per call · about 10 results per page
- [Xiaohongshu PGY related keywords](https://okdata.online/apis/xiaohongshu/pgy/keywords/related/) (`xiaohongshu.related.pgy_keywords`): $0.045 per call · about 98 results per page
- [WeChat Search suggestions](https://okdata.online/apis/wechat/keywords/related/) (`wechat.related.keywords`): $0.19 per call · about 9 results per page
- [Zhihu search suggestions](https://okdata.online/apis/zhihu/keywords/related/) (`zhihu.related.keywords`): $0.022 per call · about 10 results per page
- [Amazon keyword search volume](https://okdata.online/apis/amazon/keywords/volume/list/) (`amazon.keywords.volume.list`): $0.028 per call · about 20 results per page
- [Pinterest pin search guides](https://okdata.online/apis/pinterest/pins/keywords/list/) (`pinterest.list.pin_keywords`): $0.06 per call · about 20 results per page
- [Pinterest search suggestions](https://okdata.online/apis/pinterest/keywords/related/) (`pinterest.related.keywords`): $0.005 per call · about 12 results per page
- [Pinterest search refinements](https://okdata.online/apis/pinterest/keywords/refinements/list/) (`pinterest.list.keyword_refinements`): $0.0035 per call · about 40 results per page
- [Alibaba.com search suggestions](https://okdata.online/apis/alibaba_intl/keywords/related/) (`alibaba_intl.related.keywords`): $0.007 per call · about 10 results per page
- [Pinduoduo search suggestions](https://okdata.online/apis/pinduoduo/keywords/related/) (`pinduoduo.related.keywords`): $0.007 per call · about 20 results per page
- [Weibo searches related to a keyword](https://okdata.online/apis/weibo/keywords/related/) (`weibo.related.keywords`): $0.0025 per call · about 50 results per page
- [Bilibili search suggestions](https://okdata.online/apis/bilibili/keywords/related/) (`bilibili.related.keywords`): $0.0025 per call · about 10 results per page
- [Hongguo search suggestions](https://okdata.online/apis/hongguo/keywords/related/) (`hongguo.related.keywords`): $0.0035 per call · about 10 results per page
- [iQIYI search suggestions](https://okdata.online/apis/iqiyi/keywords/related/) (`iqiyi.related.keywords`): $0.007 per call · about 20 results per page
- [Youku search suggestions](https://okdata.online/apis/youku/keywords/related/) (`youku.related.keywords`): $0.007 per call · about 20 results per page
- [Weibo AI search related questions](https://okdata.online/apis/weibo/questions/related/) (`weibo.related.questions`): $0.0025 per call · about 3 results per page
