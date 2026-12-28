# Topic

> 一个话题（标签）页及其数据。

网页版：https://okdata.online/zh/docs/objects/topic/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | ID，可原样传给需要它的接口。 |
| `name` | string | 话题名称。 |
| `url` | string \| null | 话题页链接。 |
| `description` | string \| null | 话题简介；没有时为 null。 |
| `metrics` | TopicMetrics | 抓取时的数据。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### TopicMetrics

| 字段 | 类型 | 说明 |
|---|---|---|
| `views` | integer \| null | 话题浏览量。 |
| `posts` | integer \| null | 话题下的内容数。 |

## 返回 Topic 的接口

- [小红书话题详情](https://okdata.online/zh/apis/xiaohongshu/topics/get/) (`xiaohongshu.get.topic`): $0.022/次
- [TikTok 话题详情](https://okdata.online/zh/apis/tiktok/hashtags/get/) (`tiktok.get.hashtag`): $0.0025/次
- [微博话题搜索](https://okdata.online/zh/apis/weibo/topics/search/) (`weibo.search.topics`): $0.0025/次 · 每页约 20 条结果
- [抖音话题搜索](https://okdata.online/zh/apis/douyin/hashtags/search/) (`douyin.search.hashtags`): $0.022/次 · 每页约 20 条结果
- [知乎话题搜索](https://okdata.online/zh/apis/zhihu/topics/search/) (`zhihu.search.topics`): $0.0025/次 · 每页约 20 条结果
- [抖音话题热榜](https://okdata.online/zh/apis/douyin/hashtags/trending/) (`douyin.hashtags.trending`): $0.0025/次 · 每页约 20 条结果
- [TikTok 话题搜索](https://okdata.online/zh/apis/tiktok/hashtags/search/) (`tiktok.hashtags.search`): $0.0025/次 · 每页约 20 条结果
- [Instagram 话题搜索](https://okdata.online/zh/apis/instagram/hashtags/search/) (`instagram.hashtags.search`): $0.005/次 · 每页约 55 条结果
- [Lemon8 话题](https://okdata.online/zh/apis/lemon8/topics/get/) (`lemon8.topics.get`): $0.0025/次
- [Pinterest 今日灵感](https://okdata.online/zh/apis/pinterest/today/articles/list/) (`pinterest.list.today_articles`): $0.06/次 · 每页约 10 篇文章
- [Pinterest 精选画板](https://okdata.online/zh/apis/pinterest/boards/featured/list/) (`pinterest.list.featured_boards`): $0.06/次 · 每页约 10 条结果
- [Pinterest 兴趣分类搜索](https://okdata.online/zh/apis/pinterest/interests/search/) (`pinterest.search.interests`): $0.06/次 · 每页约 25 条结果
- [Pinterest 画板详情](https://okdata.online/zh/apis/pinterest/boards/get/) (`pinterest.get.board`): $0.0035/次
- [Pinterest 画板搜索](https://okdata.online/zh/apis/pinterest/boards/search/) (`pinterest.search.boards`): $0.06/次 · 每页约 50 条结果
- [Pinterest 账号的画板](https://okdata.online/zh/apis/pinterest/users/boards/list/) (`pinterest.list.user_boards`): $0.0035/次 · 每页约 20 条结果
- [Pinterest 画板分区](https://okdata.online/zh/apis/pinterest/boards/sections/list/) (`pinterest.list.board_sections`): $0.095/次 · 每页约 25 条结果
- [Pinterest 节日与季节](https://okdata.online/zh/apis/pinterest/seasonal_moments/list/) (`pinterest.list.seasonal_moments`): $0.0025/次 · 每页约 20 条结果
- [Pinterest 兴趣分类](https://okdata.online/zh/apis/pinterest/interests/list/) (`pinterest.list.interests`): $0.0025/次 · 每页约 20 条结果
- [Pinterest 兴趣详情](https://okdata.online/zh/apis/pinterest/interests/get/) (`pinterest.get.interest`): $0.0025/次
- [Pinterest 趋势报告](https://okdata.online/zh/apis/pinterest/trend_reports/list/) (`pinterest.list.trend_reports`): $0.0025/次 · 每页约 10 条结果
- [Pinterest 上升话题](https://okdata.online/zh/apis/pinterest/topics/trending/) (`pinterest.trending.topics`): $0.0025/次 · 每页约 10 条结果
- [Lobsters 标签](https://okdata.online/zh/apis/lobsters/tags/list/) (`lobsters.list.tags`): $0.007/次 · 每页约 120 条结果
- [Reddit 探索分类](https://okdata.online/zh/apis/reddit/topics/list/) (`reddit.list.topics`): $0.0025/次 · 每页约 26 条结果
- [TikTok 趋势话题详情](https://okdata.online/zh/apis/tiktok/trends/hashtags/metrics/) (`tiktok.metrics.trending_hashtag`): $0.0025/次
- [Google 新闻话题](https://okdata.online/zh/apis/google/news/topics/list/) (`google.list.news_topics`): $0.007/次 · 每页约 10 条结果
- [Polymarket 标签](https://okdata.online/zh/apis/polymarket/tags/list/) (`polymarket.list.tags`): $0.007/次 · 每页约 50 条结果
- [抖音话题详情](https://okdata.online/zh/apis/douyin/hashtags/get/) (`douyin.get.hashtag`): $0.0025/次
- [抖音账号粉丝爱看的话题](https://okdata.online/zh/apis/douyin/users/fans/interest_topics/list/) (`douyin.list.user_fan_interest_topics`): $0.0025/次 · 每页约 20 条结果
- [抖音巨量算数热点详情](https://okdata.online/zh/apis/douyin/index/hotspots/get/) (`douyin.get.index_hotspot`): $0.0025/次
- [小红书创作灵感](https://okdata.online/zh/apis/xiaohongshu/inspirations/list/) (`xiaohongshu.list.inspirations`): $0.022/次 · 每页约 30 条结果
- [皮皮虾话题详情](https://okdata.online/zh/apis/pipixia/hashtags/get/) (`pipixia.get.hashtag`): $0.0025/次
- [Polymarket 体育项目和联赛](https://okdata.online/zh/apis/polymarket/sports/list/) (`polymarket.list.sports`): $0.007/次 · 每页约 500 条结果
- [Google 新闻话题分栏](https://okdata.online/zh/apis/google/news/topic_sections/list/) (`google.list.topic_sections`): $0.007/次 · 每页约 10 条结果
- [B站话题搜索](https://okdata.online/zh/apis/bilibili/topics/search/) (`bilibili.search.topics`): $0.06/次 · 每页约 20 条结果
- [B站话题详情](https://okdata.online/zh/apis/bilibili/topics/get/) (`bilibili.get.topic`): $0.0025/次
- [Google News 版本列表](https://okdata.online/zh/apis/google/news/editions/list/) (`google.list.news_editions`): $0.007/次 · 每页约 50 条结果
- [微博单条热搜记录](https://okdata.online/zh/apis/weibo/trends/get/) (`weibo.get.trend`): $0.035/次
- [微博每日热搜简报](https://okdata.online/zh/apis/weibo/trends/briefs/list/) (`weibo.list.trend_briefs`): $0.0025/次 · 每页约 20 条结果
- [微博话题数据](https://okdata.online/zh/apis/weibo/topics/get/) (`weibo.get.topic`): $0.035/次
- [微博关键词声量](https://okdata.online/zh/apis/weibo/keywords/metrics/) (`weibo.metrics.keyword`): $0.035/次
- [Polymarket 系列](https://okdata.online/zh/apis/polymarket/series/list/) (`polymarket.list.series`): $0.016/次 · 每页约 20 条结果
