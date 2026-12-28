# Naver API

> 韩国最大的门户网站：博客搜索（含全文和文中提到的店铺地点）、文章详情和评论、Naver 地图上的地点评价，以及搜索联想词。

网页版：https://okdata.online/zh/apis/naver/

10 个接口，每次 $0.0025 到 $0.095。地区：海外。不需要Naver账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Naver 博客搜索](https://okdata.online/zh/apis/naver/posts/search/) | `naver.posts.search` | Post[] | $0.0035/次 · 每页约 10 条帖子 |
| [Naver 博客文章详情](https://okdata.online/zh/apis/naver/posts/get/) | `naver.posts.get` | Post | $0.0035/次 |
| [Naver 博客评论](https://okdata.online/zh/apis/naver/posts/comments/list/) | `naver.posts.comments.list` | Comment[] | $0.06/次 · 每页约 20 条评论 |
| [Naver 博客的文章](https://okdata.online/zh/apis/naver/blogs/posts/list/) | `naver.list.blog_posts` | Post[] | $0.095/次 · 每页约 20 条帖子 |
| [Naver 新闻分版块](https://okdata.online/zh/apis/naver/news/section/list/) | `naver.list.section_news` | NewsArticle[] | $0.022/次 · 每页约 30 条结果 |
| [Naver 新闻评论](https://okdata.online/zh/apis/naver/news/comments/list/) | `naver.list.news_comments` | Comment[] | $0.0025/次 · 每页约 50 条评论 |
| [Naver 新闻阅读排行](https://okdata.online/zh/apis/naver/news/trending/) | `naver.trending.news` | NewsArticle[] | $0.045/次 · 每页约 50 条结果 |
| [Naver 知识iN 问答搜索](https://okdata.online/zh/apis/naver/questions/search/) | `naver.search.questions` | Post[] | $0.009/次 · 每页约 10 条帖子 |
| [Naver 搜索联想词](https://okdata.online/zh/apis/naver/suggestions/list/) | `naver.list.search_suggestions` | Trend[] | $0.0035/次 · 每页约 10 条榜单 |
| [Naver 地点评价](https://okdata.online/zh/apis/naver/places/reviews/list/) | `naver.list.place_reviews` | Review[] | $0.0035/次 · 每页约 50 条评价 |

## 适合做什么

- 口碑分析: `naver.posts.search`, `naver.posts.get`, `naver.posts.comments.list`, `naver.list.news_comments`, `naver.search.questions`, `naver.list.place_reviews`
- 内容调研: `naver.posts.search`, `naver.posts.get`, `naver.list.blog_posts`, `naver.list.section_news`, `naver.search.questions`, `naver.list.search_suggestions`
- 找博主: `naver.list.blog_posts`
- 热点研究: `naver.list.section_news`, `naver.trending.news`, `naver.list.search_suggestions`
- 竞品监控: `naver.list.place_reviews`
