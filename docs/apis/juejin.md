# Juejin (稀土掘金) API

> China's developer community: the recommended articles with views, likes and bookmarks, and an article's full text.

Canonical page: https://okdata.online/apis/juejin/

3 endpoints, $0.035 per call. Region: Mainland China. No Juejin (稀土掘金) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Juejin recommended articles](https://okdata.online/apis/juejin/articles/recommended/list/) | `juejin.list.recommended_articles` | Post[] | $0.035 per call · about 18 posts per page |
| [Juejin article](https://okdata.online/apis/juejin/articles/get/) | `juejin.get.article` | Post | $0.035 per call |
| [Juejin article comments](https://okdata.online/apis/juejin/articles/comments/list/) | `juejin.list.article_comments` | Comment[] | $0.035 per call · about 10 comments per page |

## Good for

- Content research: `juejin.list.recommended_articles`, `juejin.get.article`, `juejin.list.article_comments`
- Trend research: `juejin.list.recommended_articles`
- Word of mouth: `juejin.list.article_comments`
