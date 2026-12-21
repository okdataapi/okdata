# 国内新闻 API

> 国内新闻：按分类、关键词或地区取，标题、来源、时间、链接和配图。

网页版：https://okdata.online/zh/apis/news/

3 个接口，每次 $0.005。地区：中国大陆。不需要国内新闻账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [国内新闻（按分类）](https://okdata.online/zh/apis/news/list/articles/) | `news.list.articles` | NewsArticle[] | $0.005/次 · 每页约 20 条结果 |
| [国内新闻搜索](https://okdata.online/zh/apis/news/search/articles/) | `news.search.articles` | NewsArticle[] | $0.005/次 · 每页约 20 条结果 |
| [地方新闻](https://okdata.online/zh/apis/news/list/local_articles/) | `news.list.local_articles` | NewsArticle[] | $0.005/次 · 每页约 10 条结果 |

## 适合做什么

- 热点研究: `news.list.articles`
- 内容调研: `news.list.articles`, `news.search.articles`, `news.list.local_articles`
- 口碑分析: `news.search.articles`, `news.list.local_articles`
