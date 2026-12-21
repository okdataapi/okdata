# Chinese news API

> Chinese news by category, keyword or region: headline, source, time, link and picture.

Canonical page: https://okdata.online/apis/news/

3 endpoints, $0.005 per call. Region: Mainland China. No Chinese news login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Chinese news by category](https://okdata.online/apis/news/list/articles/) | `news.list.articles` | NewsArticle[] | $0.005 per call · about 20 results per page |
| [Chinese news search](https://okdata.online/apis/news/search/articles/) | `news.search.articles` | NewsArticle[] | $0.005 per call · about 20 results per page |
| [Chinese local news by region](https://okdata.online/apis/news/list/local_articles/) | `news.list.local_articles` | NewsArticle[] | $0.005 per call · about 10 results per page |

## Good for

- Trend research: `news.list.articles`
- Content research: `news.list.articles`, `news.search.articles`, `news.list.local_articles`
- Word of mouth: `news.search.articles`, `news.list.local_articles`
