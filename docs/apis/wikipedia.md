# Wikipedia API

> The free encyclopedia in over 300 languages: article search with excerpts, the articles in a category, and the same article in other languages.

Canonical page: https://okdata.online/apis/wikipedia/

5 endpoints, $0.0025 to $0.19 per call. Region: Global. No Wikipedia login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Wikipedia article search](https://okdata.online/apis/wikipedia/articles/search/) | `wikipedia.search.articles` | Post[] | $0.19 per call · about 20 articles per page |
| [Wikipedia category members](https://okdata.online/apis/wikipedia/categories/members/list/) | `wikipedia.list.category_members` | Post[] | $0.19 per call · about 50 posts per page |
| [Wikipedia article in other languages](https://okdata.online/apis/wikipedia/articles/languages/list/) | `wikipedia.list.article_languages` | Post[] | $0.0025 per call · about 100 posts per page |
| [Wikipedia article](https://okdata.online/apis/wikipedia/articles/get/) | `wikipedia.get.article` | Post | $0.0025 per call |
| [Wikipedia article summary](https://okdata.online/apis/wikipedia/articles/summary/get/) | `wikipedia.get.article_summary` | Post | $0.0025 per call |

## Good for

- Content research: `wikipedia.search.articles`, `wikipedia.list.category_members`, `wikipedia.list.article_languages`, `wikipedia.get.article`, `wikipedia.get.article_summary`
