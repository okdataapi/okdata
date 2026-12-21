# 稀土掘金 API

> 国内开发者技术社区：推荐文章（带阅读、点赞和收藏数）和文章全文。

网页版：https://okdata.online/zh/apis/juejin/

3 个接口，每次 $0.035。地区：中国大陆。不需要稀土掘金账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [稀土掘金推荐文章](https://okdata.online/zh/apis/juejin/articles/recommended/list/) | `juejin.list.recommended_articles` | Post[] | $0.035/次 · 每页约 18 条帖子 |
| [稀土掘金文章全文](https://okdata.online/zh/apis/juejin/articles/get/) | `juejin.get.article` | Post | $0.035/次 |
| [稀土掘金文章评论](https://okdata.online/zh/apis/juejin/articles/comments/list/) | `juejin.list.article_comments` | Comment[] | $0.035/次 · 每页约 10 条评论 |

## 适合做什么

- 内容调研: `juejin.list.recommended_articles`, `juejin.get.article`, `juejin.list.article_comments`
- 热点研究: `juejin.list.recommended_articles`
- 口碑分析: `juejin.list.article_comments`
