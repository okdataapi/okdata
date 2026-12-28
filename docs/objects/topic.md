# Topic

> A hashtag or topic page and its counts.

Canonical page: https://okdata.online/docs/objects/topic/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | ID; pass it as is to the endpoints that take one. |
| `name` | string | Name of the topic. |
| `url` | string \| null | Link to the topic page. |
| `description` | string \| null | What the topic page says it is about; null when it says nothing. |
| `metrics` | TopicMetrics | Counts at fetch time. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### TopicMetrics

| Field | Type | Description |
|---|---|---|
| `views` | integer \| null | Views of the topic page. |
| `posts` | integer \| null | Posts under the topic. |

## Endpoints that return a Topic

- [Xiaohongshu topic detail](https://okdata.online/apis/xiaohongshu/topics/get/) (`xiaohongshu.get.topic`): $0.022 per call
- [TikTok hashtag detail](https://okdata.online/apis/tiktok/hashtags/get/) (`tiktok.get.hashtag`): $0.0025 per call
- [Weibo topic search](https://okdata.online/apis/weibo/topics/search/) (`weibo.search.topics`): $0.0025 per call · about 20 results per page
- [Douyin hashtag search](https://okdata.online/apis/douyin/hashtags/search/) (`douyin.search.hashtags`): $0.022 per call · about 20 results per page
- [Zhihu topic search](https://okdata.online/apis/zhihu/topics/search/) (`zhihu.search.topics`): $0.0025 per call · about 20 results per page
- [Douyin trending hashtags](https://okdata.online/apis/douyin/hashtags/trending/) (`douyin.hashtags.trending`): $0.0025 per call · about 20 results per page
- [TikTok hashtag search](https://okdata.online/apis/tiktok/hashtags/search/) (`tiktok.hashtags.search`): $0.0025 per call · about 20 results per page
- [Instagram hashtag search](https://okdata.online/apis/instagram/hashtags/search/) (`instagram.hashtags.search`): $0.005 per call · about 55 results per page
- [Lemon8 topic](https://okdata.online/apis/lemon8/topics/get/) (`lemon8.topics.get`): $0.0025 per call
- [Pinterest Today](https://okdata.online/apis/pinterest/today/articles/list/) (`pinterest.list.today_articles`): $0.06 per call · about 10 articles per page
- [Pinterest featured boards](https://okdata.online/apis/pinterest/boards/featured/list/) (`pinterest.list.featured_boards`): $0.06 per call · about 10 results per page
- [Pinterest interest search](https://okdata.online/apis/pinterest/interests/search/) (`pinterest.search.interests`): $0.06 per call · about 25 results per page
- [Pinterest board](https://okdata.online/apis/pinterest/boards/get/) (`pinterest.get.board`): $0.0035 per call
- [Pinterest board search](https://okdata.online/apis/pinterest/boards/search/) (`pinterest.search.boards`): $0.06 per call · about 50 results per page
- [Pinterest account's boards](https://okdata.online/apis/pinterest/users/boards/list/) (`pinterest.list.user_boards`): $0.0035 per call · about 20 results per page
- [Pinterest board sections](https://okdata.online/apis/pinterest/boards/sections/list/) (`pinterest.list.board_sections`): $0.095 per call · about 25 results per page
- [Pinterest holidays and seasons](https://okdata.online/apis/pinterest/seasonal_moments/list/) (`pinterest.list.seasonal_moments`): $0.0025 per call · about 20 results per page
- [Pinterest interests](https://okdata.online/apis/pinterest/interests/list/) (`pinterest.list.interests`): $0.0025 per call · about 20 results per page
- [Pinterest interest](https://okdata.online/apis/pinterest/interests/get/) (`pinterest.get.interest`): $0.0025 per call
- [Pinterest trend reports](https://okdata.online/apis/pinterest/trend_reports/list/) (`pinterest.list.trend_reports`): $0.0025 per call · about 10 results per page
- [Pinterest trending topics](https://okdata.online/apis/pinterest/topics/trending/) (`pinterest.trending.topics`): $0.0025 per call · about 10 results per page
- [Lobsters tags](https://okdata.online/apis/lobsters/tags/list/) (`lobsters.list.tags`): $0.007 per call · about 120 results per page
- [Reddit Explore topics](https://okdata.online/apis/reddit/topics/list/) (`reddit.list.topics`): $0.0025 per call · about 26 results per page
- [TikTok trending hashtag figures](https://okdata.online/apis/tiktok/trends/hashtags/metrics/) (`tiktok.metrics.trending_hashtag`): $0.0025 per call
- [Google News topics](https://okdata.online/apis/google/news/topics/list/) (`google.list.news_topics`): $0.007 per call · about 10 results per page
- [Polymarket tags](https://okdata.online/apis/polymarket/tags/list/) (`polymarket.list.tags`): $0.007 per call · about 50 results per page
- [Douyin hashtag detail](https://okdata.online/apis/douyin/hashtags/get/) (`douyin.get.hashtag`): $0.0025 per call
- [Hashtags a Douyin account's fans watch](https://okdata.online/apis/douyin/users/fans/interest_topics/list/) (`douyin.list.user_fan_interest_topics`): $0.0025 per call · about 20 results per page
- [Douyin index: hot topic detail](https://okdata.online/apis/douyin/index/hotspots/get/) (`douyin.get.index_hotspot`): $0.0025 per call
- [Xiaohongshu creator inspirations](https://okdata.online/apis/xiaohongshu/inspirations/list/) (`xiaohongshu.list.inspirations`): $0.022 per call · about 30 results per page
- [A Pipixia hashtag](https://okdata.online/apis/pipixia/hashtags/get/) (`pipixia.get.hashtag`): $0.0025 per call
- [Polymarket sports and leagues](https://okdata.online/apis/polymarket/sports/list/) (`polymarket.list.sports`): $0.007 per call · about 500 results per page
- [Google News topic sections](https://okdata.online/apis/google/news/topic_sections/list/) (`google.list.topic_sections`): $0.007 per call · about 10 results per page
- [Bilibili topic search](https://okdata.online/apis/bilibili/topics/search/) (`bilibili.search.topics`): $0.06 per call · about 20 results per page
- [Bilibili topic](https://okdata.online/apis/bilibili/topics/get/) (`bilibili.get.topic`): $0.0025 per call
- [Google News editions](https://okdata.online/apis/google/news/editions/list/) (`google.list.news_editions`): $0.007 per call · about 50 results per page
- [Weibo hot search record](https://okdata.online/apis/weibo/trends/get/) (`weibo.get.trend`): $0.035 per call
- [Weibo's daily brief of hot searches](https://okdata.online/apis/weibo/trends/briefs/list/) (`weibo.list.trend_briefs`): $0.0025 per call · about 20 results per page
- [Weibo topic numbers](https://okdata.online/apis/weibo/topics/get/) (`weibo.get.topic`): $0.035 per call
- [Weibo keyword volume](https://okdata.online/apis/weibo/keywords/metrics/) (`weibo.metrics.keyword`): $0.035 per call
- [Polymarket series](https://okdata.online/apis/polymarket/series/list/) (`polymarket.list.series`): $0.016 per call · about 20 results per page
