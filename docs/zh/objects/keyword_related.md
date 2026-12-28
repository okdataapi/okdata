# KeywordRelated

> 与所查关键词相关的词、相关方式和热度。

网页版：https://okdata.online/zh/docs/objects/keyword_related/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `keyword` | string | 关联词。 |
| `related_to` | string | 所查的关键词。 |
| `relation` | string \| null | 关联方式：一起被搜（query）、在内容里一起出现（posts）、之前搜（prior）、之后搜（after），或输入时的联想词（suggestion）。 |
| `rank` | integer \| null | 在同一关联方式下的排名，从 1 开始。 |
| `relevance` | number \| null | 相关程度，0 到 1。 |
| `search_index` | integer \| null | 它的搜索指数（平台的度量，不是次数）；平台未给出时为 null。 |
| `composite_index` | integer \| null | 它的综合指数（平台对关注度的度量，不是次数）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 KeywordRelated 的接口

- [抖音搜索框联想词](https://okdata.online/zh/apis/douyin/keywords/related/) (`douyin.related.keywords`): $0.022/次 · 每页约 10 条结果
- [抖音巨量算数关联词](https://okdata.online/zh/apis/douyin/index/keywords/related/) (`douyin.related.index_keywords`): $0.0025/次 · 每页约 170 条结果
- [小红书搜索联想词](https://okdata.online/zh/apis/xiaohongshu/keywords/related/) (`xiaohongshu.related.keywords`): $0.022/次 · 每页约 10 条结果
- [小红书蒲公英关联词](https://okdata.online/zh/apis/xiaohongshu/pgy/keywords/related/) (`xiaohongshu.related.pgy_keywords`): $0.045/次 · 每页约 98 条结果
- [微信搜一搜推荐词](https://okdata.online/zh/apis/wechat/keywords/related/) (`wechat.related.keywords`): $0.19/次 · 每页约 9 条结果
- [知乎搜索联想词](https://okdata.online/zh/apis/zhihu/keywords/related/) (`zhihu.related.keywords`): $0.022/次 · 每页约 10 条结果
- [Amazon 关键词搜索量](https://okdata.online/zh/apis/amazon/keywords/volume/list/) (`amazon.keywords.volume.list`): $0.028/次 · 每页约 20 条结果
- [Pinterest Pin 关联搜索词](https://okdata.online/zh/apis/pinterest/pins/keywords/list/) (`pinterest.list.pin_keywords`): $0.06/次 · 每页约 20 条结果
- [Pinterest 搜索框联想词](https://okdata.online/zh/apis/pinterest/keywords/related/) (`pinterest.related.keywords`): $0.005/次 · 每页约 12 条结果
- [Pinterest 搜索细分词](https://okdata.online/zh/apis/pinterest/keywords/refinements/list/) (`pinterest.list.keyword_refinements`): $0.0035/次 · 每页约 40 条结果
- [阿里巴巴国际站搜索联想词](https://okdata.online/zh/apis/alibaba_intl/keywords/related/) (`alibaba_intl.related.keywords`): $0.007/次 · 每页约 10 条结果
- [拼多多搜索联想词](https://okdata.online/zh/apis/pinduoduo/keywords/related/) (`pinduoduo.related.keywords`): $0.007/次 · 每页约 20 条结果
- [微博相似搜索词](https://okdata.online/zh/apis/weibo/keywords/related/) (`weibo.related.keywords`): $0.0025/次 · 每页约 50 条结果
- [B站搜索联想词](https://okdata.online/zh/apis/bilibili/keywords/related/) (`bilibili.related.keywords`): $0.0025/次 · 每页约 10 条结果
- [红果短剧搜索联想词](https://okdata.online/zh/apis/hongguo/keywords/related/) (`hongguo.related.keywords`): $0.0035/次 · 每页约 10 条结果
- [爱奇艺搜索联想词](https://okdata.online/zh/apis/iqiyi/keywords/related/) (`iqiyi.related.keywords`): $0.007/次 · 每页约 20 条结果
- [优酷搜索联想词](https://okdata.online/zh/apis/youku/keywords/related/) (`youku.related.keywords`): $0.007/次 · 每页约 20 条结果
- [微博智搜相关问题](https://okdata.online/zh/apis/weibo/questions/related/) (`weibo.related.questions`): $0.0025/次 · 每页约 3 条结果
