# KeywordHistory

> 关键词在平台指数工具里的逐日指数。

网页版：https://okdata.online/zh/docs/objects/keyword_history/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `keyword` | string | 关键词。 |
| `points` | KeywordPoint[] | 按时间段一条，从早到晚：国内平台的指数一天一条；Google Trends 按所选时间范围一天或一周一条。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### KeywordPoint

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | string | 时间段的开始，写成该日期的 UTC 零点：国内平台的指数是中国时间（UTC+8）的一个自然日；Google Trends 是那一天，或那一周的第一天（周日）。 |
| `search_index` | integer \| null | 该时间段的搜索指数：平台对搜索热度的度量，不是搜索次数（Google Trends 为 0 到 100，100 是所查关键词里的最高点）；指数还没出或 Google Trends 没有数据时为 null。 |
| `composite_index` | integer \| null | 当天的综合指数：平台对相关内容关注度的度量，不是次数；指数还没出的日子为 null。 |
| `notes` | integer \| null | 当天与该词相关的内容数。 |
| `impressions` | integer \| null | 这些内容当天的曝光次数。 |
| `views` | integer \| null | 这些内容当天的阅读次数。 |
| `engagements` | integer \| null | 这些内容当天的互动数。 |

## 返回 KeywordHistory 的接口

- [抖音巨量算数关键词热度趋势](https://okdata.online/zh/apis/douyin/index/keywords/history/) (`douyin.history.index_keyword`): $0.007/次 · 每页约 1 条结果
- [小红书蒲公英关键词搜索指数](https://okdata.online/zh/apis/xiaohongshu/pgy/keywords/history/) (`xiaohongshu.history.pgy_keyword`): $0.045/次
- [微信指数](https://okdata.online/zh/apis/wechat/index/keywords/history/) (`wechat.history.index_keyword`): $0.19/次 · 每页约 1 条结果
- [百度指数关键词搜索指数](https://okdata.online/zh/apis/baidu/index/keywords/history/) (`baidu.index.keywords.history`): $0.075/次
- [Pinterest 商品类目趋势](https://okdata.online/zh/apis/pinterest/product_categories/history/) (`pinterest.history.product_category`): $0.007/次
- [Pinterest 相关搜索的走势](https://okdata.online/zh/apis/pinterest/keywords/related/history/) (`pinterest.history.related_keywords`): $0.0025/次 · 每页约 5 条结果
- [Google Trends 搜索热度走势](https://okdata.online/zh/apis/google/trends/interest/history/) (`google.history.search_interest`): $0.022/次 · 每页约 5 条结果
- [微博话题走势](https://okdata.online/zh/apis/weibo/topics/history/) (`weibo.history.topic`): $0.06/次
- [微博关键词走势](https://okdata.online/zh/apis/weibo/keywords/history/) (`weibo.history.keyword`): $0.06/次
- [微博智搜指数](https://okdata.online/zh/apis/weibo/ai_search/index/history/) (`weibo.history.ai_search_index`): $0.012/次
