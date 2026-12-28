网页版：https://okdata.online/zh/answers/douyin-index-keyword-trend-api/

# 抖音指数（巨量算数）的关键词热度趋势怎么用接口拿？

> 按天拿抖音巨量算数里关键词的搜索指数和综合指数，一次最多 5 个词；顺带拿关联词和搜索人群画像。参数怎么填、数据晚几天、怎么算钱。

**简短回答：**用 okdata 的抖音巨量算数关键词热度趋势，传 1 到 5 个关键词和起止日期，按天返回每个词的搜索指数和综合指数，$0.007 一次。关联词 $0.0025 一次，人群画像 $0.0025 一次。每周给 20 个词各拉一遍趋势、关联词和人群，共 $0.128。

巨量算数是抖音官方的数据平台，网页上能看关键词的热度曲线、关联词和人群画像，适合看图。要是想把几十个词每天的指数放进表格或看板，跟投放、销量放在一起比，就需要能程序化取数。下面三个接口分别给出巨量算数里一个关键词的热度趋势、关联词和人群画像。

## 调用步骤

1. **热度趋势。** 调[抖音巨量算数关键词热度趋势](/zh/apis/douyin/index/keywords/history/)。一个词用 `keyword`，多个词用 `keywords=咖啡,奶茶`（最多 5 个，用英文逗号隔开）；`since` 和 `until` 是起止日期，按北京时间的自然日算。每个词返回一条，`points` 里是每天的 `search_index`（搜索指数）和 `composite_index`（综合指数）。
2. **关联词。** 调[抖音巨量算数关联词](/zh/apis/douyin/index/keywords/related/)，传 `keyword` 和 `until`。关联词按自然周（周一到周日）发布，返回 `until` 当天或之前最近一个完整周的结果，每个词带 `relation`、`rank`、`relevance` 和它自己的两个指数。
3. **人群画像。** 调[抖音巨量算数关键词人群画像](/zh/apis/douyin/index/keywords/audience/get/)，传 `keyword`、`since`、`until`，返回年龄、性别、省份、城市、城市等级和兴趣分布，每一项都有占比 `share` 和 `tgi`。

```bash
curl -G "https://api.okdata.online/v1/douyin/history/index_keyword" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'keywords=咖啡,奶茶' \
  --data-urlencode 'since=2026-10-01' \
  --data-urlencode 'until=2026-11-18'
```

## 实测示例

2026 年 11 月 20 日凌晨用上面这条请求查了“咖啡”和“奶茶”，返回 2 条，每条 49 个点，从 10 月 1 日一直到 11 月 18 日。“咖啡”最后一天是：

```json
{ "date": "2026-11-18T00:00:00Z", "search_index": 4700992, "composite_index": 1695378 }
```

同一天“奶茶”的搜索指数是 1896738。“咖啡”截至 11 月 16 日那一周的关联词返回 173 个，其中 86 个是 `query`（一起被搜的词），87 个是 `posts`（在视频里一起出现的词）。11 月 1 日到 15 日的人群画像里，女性占 53%，31 到 40 岁占 31.2%，18 到 23 岁的 TGI 最高，约 174。

## 费用

| 做法 | 调用次数 | 费用 |
|---|---|---|
| 5 个词的趋势 | 1 | $0.007 |
| 1 个词的趋势、关联词和人群 | 3 | $0.012 |
| 每周 20 个词，三样都拉 | 44 | $0.128 |

趋势接口一次能带 5 个词，按 5 个一组发，调用次数最少。

## 注意事项

- **指数是平台算出来的分，不是次数。** 搜索指数 470 万不等于有 470 万次搜索。同一个指数下不同词之间可以比，跟播放量、搜索次数不能直接比。
- **数据晚一两天。** 巨量算数的指数一般滞后一到两天发布，最近一两天可能没有点或为 null。我们这次 20 日凌晨查，已经有 18 日的数据。
- **没收录的词不会返回。** 传 5 个词可能只回来 3 条，按 `keyword` 对一下哪个没有。
- **关联词的顺序。** 先是一起被搜的词（`relation: query`），再是视频里一起出现的词（`posts`），每组按 `rank` 排，1 最相关。名次只在同一种 `relation` 里比，可能跳号，所以要按 `relation` 分开看。
- **关联词按周出。** 新的一周要到下周初才发布，在那之前查当周会是空列表。
- **关键词里不能有逗号。** 逗号用来分隔多个词。

## 相关

- 实时热点榜：[抖音热搜榜](/zh/tools/hot-search/douyin/)；[巨量算数实时热点榜](/zh/tools/hot-search/douyin/index-topics/)和它基本是同一批话题
- 指数和热度值怎么理解：[热搜榜上的热度值，是搜索次数吗？](/zh/answers/hot-search-heat-value-meaning/)
- 看具体是哪些视频在讲这个词：[有没有按关键词搜索抖音视频的 API？](/zh/answers/douyin-video-search-api/)
- 用这些数据做选题和趋势判断：[趋势研究](/zh/solutions/trend-research/)

## 用到的接口

- [抖音巨量算数关键词热度趋势](https://okdata.online/zh/apis/douyin/index/keywords/history/) `douyin.index.keywords.history`：$0.007/次 · 每页约 1 条结果
- [抖音巨量算数关联词](https://okdata.online/zh/apis/douyin/index/keywords/related/) `douyin.index.keywords.related`：$0.0025/次 · 每页约 170 条结果
- [抖音巨量算数关键词人群画像](https://okdata.online/zh/apis/douyin/index/keywords/audience/get/) `douyin.index.keywords.audience.get`：$0.0025/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [冬季商品在抖音上哪天搜得最多？怎么查自己的品类？](https://okdata.online/zh/answers/douyin-seasonal-search-timing/)
- [做竞品监控，有没有能同时拿抖音、小红书、B站数据的 API 服务？](https://okdata.online/zh/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [扣子（Coze）或 Dify 工作流里，怎么不用 Cookie 拿到抖音、小红书数据？](https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-20）：

- https://www.zhihu.com/question/417439409
- https://developer.open-douyin.com/forum/synthesize/post/6401c10d5403f7fe0f82a0b8

更新于 2026-11-20
