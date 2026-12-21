# 维基百科 API

> 300 多种语言的免费百科全书：词条搜索（带摘要）、分类下的词条，以及同一词条的其他语言版本。

网页版：https://okdata.online/zh/apis/wikipedia/

5 个接口，每次 $0.0025 到 $0.19。地区：海外。不需要维基百科账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [维基百科词条搜索](https://okdata.online/zh/apis/wikipedia/articles/search/) | `wikipedia.search.articles` | Post[] | $0.19/次 · 每页约 20 篇文章 |
| [维基百科分类下的条目](https://okdata.online/zh/apis/wikipedia/categories/members/list/) | `wikipedia.list.category_members` | Post[] | $0.19/次 · 每页约 50 条帖子 |
| [维基百科词条的其他语言版本](https://okdata.online/zh/apis/wikipedia/articles/languages/list/) | `wikipedia.list.article_languages` | Post[] | $0.0025/次 · 每页约 100 条帖子 |
| [维基百科词条全文](https://okdata.online/zh/apis/wikipedia/articles/get/) | `wikipedia.get.article` | Post | $0.0025/次 |
| [维基百科词条摘要](https://okdata.online/zh/apis/wikipedia/articles/summary/get/) | `wikipedia.get.article_summary` | Post | $0.0025/次 |

## 适合做什么

- 内容调研: `wikipedia.search.articles`, `wikipedia.list.category_members`, `wikipedia.list.article_languages`, `wikipedia.get.article`, `wikipedia.get.article_summary`
