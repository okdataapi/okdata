# NewsArticle

> A news article as Google News lists it: headline, link, publication, authors and time.

Canonical page: https://okdata.online/docs/objects/news_article/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `rank` | integer | Place in the list, from 1. |
| `title` | string | Headline. |
| `url` | string | The article. |
| `source` | string \| null | The publication's name. |
| `authors` | string[] \| null | Bylines, where Google lists them. |
| `published_at` | string \| null | When it was published, ISO 8601 in UTC. |
| `thumbnail_url` | string \| null | Thumbnail. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a NewsArticle

- [Chinese news by category](https://okdata.online/apis/news/list/articles/) (`news.list.articles`): $0.005 per call · about 20 results per page
- [Chinese news search](https://okdata.online/apis/news/search/articles/) (`news.search.articles`): $0.005 per call · about 20 results per page
- [Chinese local news by region](https://okdata.online/apis/news/list/local_articles/) (`news.list.local_articles`): $0.005 per call · about 10 results per page
- [Google News search](https://okdata.online/apis/google/news/search/) (`google.news.search`): $0.007 per call · about 100 results per page
- [Yahoo Finance news for a ticker](https://okdata.online/apis/yahoo_finance/news/list/) (`yahoo_finance.list.news`): $0.0035 per call · about 10 results per page
- [Crypto news](https://okdata.online/apis/crypto/news/list/) (`crypto.list.news`): $0.012 per call · about 20 results per page
- [Google News top stories](https://okdata.online/apis/google/news/headlines/list/) (`google.list.news_headlines`): $0.016 per call · about 20 results per page
- [Google News by topic](https://okdata.online/apis/google/news/topic_articles/list/) (`google.list.topic_news`): $0.016 per call · about 20 results per page
- [Google News local news](https://okdata.online/apis/google/news/local/list/) (`google.list.local_news`): $0.035 per call · about 20 results per page
- [A publisher's news on Google News](https://okdata.online/apis/google/news/publisher/list/) (`google.list.publisher_news`): $0.016 per call · about 20 results per page
- [Google News story coverage](https://okdata.online/apis/google/news/story/list/) (`google.list.story_coverage`): $0.016 per call · about 20 results per page
- [Google News breaking news](https://okdata.online/apis/google/news/breaking/list/) (`google.list.breaking_news`): $0.016 per call · about 20 results per page
- [Naver News by section](https://okdata.online/apis/naver/news/section/list/) (`naver.list.section_news`): $0.022 per call · about 30 results per page
- [Naver News most read](https://okdata.online/apis/naver/news/trending/) (`naver.trending.news`): $0.045 per call · about 50 results per page
- [Douyin Xingtu trend guides](https://okdata.online/apis/douyin/xingtu/trend_guides/list/) (`douyin.list.xingtu_trend_guides`): $0.005 per call · about 71 results per page
- [Douyin Xingtu marketing cases](https://okdata.online/apis/douyin/xingtu/marketing_cases/list/) (`douyin.list.xingtu_marketing_cases`): $0.005 per call · about 25 results per page
- [Google News about a person, company or place](https://okdata.online/apis/google/news/entity/list/) (`google.list.entity_news`): $0.016 per call · about 20 results per page
- [Google News section](https://okdata.online/apis/google/news/section/list/) (`google.list.section_news`): $0.016 per call · about 20 results per page
