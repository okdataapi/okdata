# NewsArticle

> Google 新闻里的一篇报道：标题、链接、媒体、作者和发布时间。

网页版：https://okdata.online/zh/docs/objects/news_article/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `rank` | integer | 在列表里的位置，从 1 开始。 |
| `title` | string | 标题。 |
| `url` | string | 文章地址。 |
| `source` | string \| null | 媒体名称。 |
| `authors` | string[] \| null | 作者（Google 列出的话）。 |
| `published_at` | string \| null | 发布时间，ISO 8601，UTC。 |
| `thumbnail_url` | string \| null | 缩略图。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 NewsArticle 的接口

- [国内新闻（按分类）](https://okdata.online/zh/apis/news/list/articles/) (`news.list.articles`): $0.005/次 · 每页约 20 条结果
- [国内新闻搜索](https://okdata.online/zh/apis/news/search/articles/) (`news.search.articles`): $0.005/次 · 每页约 20 条结果
- [地方新闻](https://okdata.online/zh/apis/news/list/local_articles/) (`news.list.local_articles`): $0.005/次 · 每页约 10 条结果
- [Google 新闻搜索](https://okdata.online/zh/apis/google/news/search/) (`google.news.search`): $0.007/次 · 每页约 100 条结果
- [Yahoo Finance 个股新闻](https://okdata.online/zh/apis/yahoo_finance/news/list/) (`yahoo_finance.list.news`): $0.0035/次 · 每页约 10 条结果
- [加密货币新闻](https://okdata.online/zh/apis/crypto/news/list/) (`crypto.list.news`): $0.012/次 · 每页约 20 条结果
- [Google 新闻头条](https://okdata.online/zh/apis/google/news/headlines/list/) (`google.list.news_headlines`): $0.016/次 · 每页约 20 条结果
- [Google 新闻分话题](https://okdata.online/zh/apis/google/news/topic_articles/list/) (`google.list.topic_news`): $0.016/次 · 每页约 20 条结果
- [Google 新闻本地新闻](https://okdata.online/zh/apis/google/news/local/list/) (`google.list.local_news`): $0.035/次 · 每页约 20 条结果
- [Google 新闻上某家媒体的报道](https://okdata.online/zh/apis/google/news/publisher/list/) (`google.list.publisher_news`): $0.016/次 · 每页约 20 条结果
- [Google 新闻同一事件的报道](https://okdata.online/zh/apis/google/news/story/list/) (`google.list.story_coverage`): $0.016/次 · 每页约 20 条结果
- [Google 新闻突发](https://okdata.online/zh/apis/google/news/breaking/list/) (`google.list.breaking_news`): $0.016/次 · 每页约 20 条结果
- [Naver 新闻分版块](https://okdata.online/zh/apis/naver/news/section/list/) (`naver.list.section_news`): $0.022/次 · 每页约 30 条结果
- [Naver 新闻阅读排行](https://okdata.online/zh/apis/naver/news/trending/) (`naver.trending.news`): $0.045/次 · 每页约 50 条结果
- [抖音星图内容趋势指南](https://okdata.online/zh/apis/douyin/xingtu/trend_guides/list/) (`douyin.list.xingtu_trend_guides`): $0.005/次 · 每页约 71 条结果
- [抖音星图营销案例](https://okdata.online/zh/apis/douyin/xingtu/marketing_cases/list/) (`douyin.list.xingtu_marketing_cases`): $0.005/次 · 每页约 25 条结果
- [Google 新闻：某个人物、公司或地点](https://okdata.online/zh/apis/google/news/entity/list/) (`google.list.entity_news`): $0.016/次 · 每页约 20 条结果
- [Google 新闻分栏新闻](https://okdata.online/zh/apis/google/news/section/list/) (`google.list.section_news`): $0.016/次 · 每页约 20 条结果
