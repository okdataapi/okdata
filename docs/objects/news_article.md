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

## Endpoints that return a NewsArticle

- [Chinese news by category](https://okdata.online/apis/news/list/articles/) (`news.list.articles`): $0.005 per call · about 20 results per page
- [Chinese news search](https://okdata.online/apis/news/search/articles/) (`news.search.articles`): $0.005 per call · about 20 results per page
- [Chinese local news by region](https://okdata.online/apis/news/list/local_articles/) (`news.list.local_articles`): $0.005 per call · about 10 results per page
- [Google News search](https://okdata.online/apis/google/news/search/) (`google.news.search`): $0.007 per call · about 100 results per page
