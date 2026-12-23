# Chinese news API

> Chinese news by category, keyword or region: headline, source, time, link and picture.

Canonical page: https://okdata.online/apis/news/

5 endpoints, $0.0025 to $0.005 per call. Region: Mainland China. No Chinese news login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Chinese news by category](https://okdata.online/apis/news/list/articles/) | `news.list.articles` | NewsArticle[] | $0.005 per call · about 20 results per page |
| [Chinese news search](https://okdata.online/apis/news/search/articles/) | `news.search.articles` | NewsArticle[] | $0.005 per call · about 20 results per page |
| [Chinese local news by region](https://okdata.online/apis/news/list/local_articles/) | `news.list.local_articles` | NewsArticle[] | $0.005 per call · about 10 results per page |
| [Tencent hot searches](https://okdata.online/apis/news/tencent/trends/list/) | `news.trending.tencent_hot_searches` | Trend[] | $0.0025 per call · about 40 board entries per page |
| [Daily news brief](https://okdata.online/apis/news/briefs/list/) | `news.list.daily_briefs` | Snippet[] | $0.0025 per call · about 40 results per page |

## Good for

- Trend research: `news.list.articles`, `news.trending.tencent_hot_searches`, `news.list.daily_briefs`
- Content research: `news.list.articles`, `news.search.articles`, `news.list.local_articles`, `news.list.daily_briefs`
- Word of mouth: `news.search.articles`, `news.list.local_articles`
