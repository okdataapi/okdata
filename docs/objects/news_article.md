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

- [Google News search](https://okdata.online/apis/google/news/search/) (`google.news.search`): $0.005 per call · about 100 results per page
