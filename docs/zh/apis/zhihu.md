# 知乎 API

> 问题和回答、文章、专栏、用户和热榜。

网页版：https://okdata.online/zh/apis/zhihu/

36 个接口，每次 $0.0025 到 $0.06。地区：中国大陆。不需要知乎账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [知乎内容搜索](https://okdata.online/zh/apis/zhihu/posts/search/) | `zhihu.search.posts` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [知乎问题回答](https://okdata.online/zh/apis/zhihu/questions/answers/list/) | `zhihu.list.question_answers` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [知乎问题详情](https://okdata.online/zh/apis/zhihu/questions/get/) | `zhihu.get.question` | Post | $0.0025/次 |
| [知乎相关问题](https://okdata.online/zh/apis/zhihu/questions/related/list/) | `zhihu.questions.related.list` | Post[] | $0.0025/次 · 每页约 5 条帖子 |
| [知乎回答详情](https://okdata.online/zh/apis/zhihu/answers/get/) | `zhihu.get.answer` | Post | $0.0025/次 |
| [知乎回答评论](https://okdata.online/zh/apis/zhihu/answers/comments/list/) | `zhihu.list.answer_comments` | Comment[] | $0.0025/次 · 每页约 10 条评论 |
| [知乎评论回复](https://okdata.online/zh/apis/zhihu/comments/replies/list/) | `zhihu.list.comment_replies` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [知乎文章详情](https://okdata.online/zh/apis/zhihu/articles/get/) | `zhihu.get.article` | Post | $0.0025/次 |
| [知乎专栏文章列表](https://okdata.online/zh/apis/zhihu/columns/articles/list/) | `zhihu.list.column_articles` | Post[] | $0.0025/次 · 每页约 20 篇文章 |
| [知乎想法详情](https://okdata.online/zh/apis/zhihu/pins/get/) | `zhihu.get.pin` | Post | $0.0025/次 |
| [知乎热榜](https://okdata.online/zh/apis/zhihu/trends/list/) | `zhihu.list.trends` | Trend[] | $0.0025/次 · 每页约 30 条榜单 |
| [知乎用户资料](https://okdata.online/zh/apis/zhihu/users/get/) | `zhihu.get.user` | Account | $0.0025/次 |
| [知乎用户搜索](https://okdata.online/zh/apis/zhihu/users/search/) | `zhihu.search.users` | Account[] | $0.0025/次 · 每页约 20 个账号 |
| [知乎用户回答](https://okdata.online/zh/apis/zhihu/users/answers/list/) | `zhihu.list.user_answers` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [知乎用户文章](https://okdata.online/zh/apis/zhihu/users/articles/list/) | `zhihu.list.user_articles` | Post[] | $0.0025/次 · 每页约 20 篇文章 |
| [知乎用户想法](https://okdata.online/zh/apis/zhihu/users/pins/list/) | `zhihu.list.user_pins` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [知乎话题搜索](https://okdata.online/zh/apis/zhihu/topics/search/) | `zhihu.search.topics` | Topic[] | $0.0025/次 · 每页约 20 条结果 |
| [知乎搜索联想词](https://okdata.online/zh/apis/zhihu/keywords/related/) | `zhihu.related.keywords` | KeywordRelated[] | $0.022/次 · 每页约 10 条结果 |
| [知乎用户提问](https://okdata.online/zh/apis/zhihu/users/questions/list/) | `zhihu.list.user_questions` | Post[] | $0.06/次 · 每页约 20 条帖子 |
| [知乎用户专栏](https://okdata.online/zh/apis/zhihu/users/columns/list/) | `zhihu.list.user_columns` | ChannelsCollection[] | $0.06/次 · 每页约 20 条结果 |
| [知乎用户收藏夹](https://okdata.online/zh/apis/zhihu/users/collections/list/) | `zhihu.list.user_collections` | ChannelsCollection[] | $0.06/次 · 每页约 20 条结果 |
| [知乎收藏夹内容](https://okdata.online/zh/apis/zhihu/collections/items/list/) | `zhihu.list.collection_items` | Post[] | $0.06/次 · 每页约 20 条帖子 |
| [知乎专栏搜索](https://okdata.online/zh/apis/zhihu/columns/search/) | `zhihu.search.columns` | ChannelsCollection[] | $0.0025/次 · 每页约 20 条结果 |
| [知乎想法评论](https://okdata.online/zh/apis/zhihu/pins/comments/list/) | `zhihu.list.pin_comments` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [知乎问题评论](https://okdata.online/zh/apis/zhihu/questions/comments/list/) | `zhihu.list.question_comments` | Comment[] | $0.0025/次 · 每页约 10 条评论 |
| [知乎文章评论](https://okdata.online/zh/apis/zhihu/articles/comments/list/) | `zhihu.list.article_comments` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [知乎直答 AI 回答](https://okdata.online/zh/apis/zhihu/ai_answers/get/) | `zhihu.get.ai_answer` | Serp | $0.012/次 |
| [知乎视频搜索](https://okdata.online/zh/apis/zhihu/videos/search/) | `zhihu.search.videos` | Post[] | $0.0025/次 · 每页约 20 条视频 |
| [知乎论文搜索](https://okdata.online/zh/apis/zhihu/papers/search/) | `zhihu.search.papers` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [知乎电子书搜索](https://okdata.online/zh/apis/zhihu/ebooks/search/) | `zhihu.search.ebooks` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [知乎盐选内容搜索](https://okdata.online/zh/apis/zhihu/paid_stories/search/) | `zhihu.search.paid_stories` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [知乎文章的推荐阅读](https://okdata.online/zh/apis/zhihu/articles/related/) | `zhihu.related.articles` | Post[] | $0.0025/次 · 每页约 12 篇文章 |
| [知乎搜索发现](https://okdata.online/zh/apis/zhihu/search_discoveries/list/) | `zhihu.list.search_discoveries` | Trend[] | $0.0025/次 · 每页约 12 条榜单 |
| [知乎用户被收录的文章](https://okdata.online/zh/apis/zhihu/users/included_articles/list/) | `zhihu.list.user_included_articles` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [知乎首页推荐](https://okdata.online/zh/apis/zhihu/home/posts/list/) | `zhihu.list.home_posts` | Post[] | $0.0025/次 · 每页约 6 条帖子 |
| [知乎热搜（带热度）](https://okdata.online/zh/apis/zhihu/hot_searches/list/) | `zhihu.list.hot_searches` | Trend[] | $0.022/次 · 每页约 30 条榜单 |

## 适合做什么

- 口碑分析: `zhihu.search.posts`, `zhihu.list.question_answers`, `zhihu.get.question`, `zhihu.questions.related.list`, `zhihu.get.answer`, `zhihu.list.answer_comments`, `zhihu.list.comment_replies`, `zhihu.list.pin_comments`, `zhihu.list.question_comments`, `zhihu.list.article_comments`
- 内容调研: `zhihu.search.posts`, `zhihu.list.question_answers`, `zhihu.get.question`, `zhihu.questions.related.list`, `zhihu.get.answer`, `zhihu.get.article`, `zhihu.list.column_articles`, `zhihu.get.pin`, `zhihu.list.user_answers`, `zhihu.list.user_articles`, `zhihu.list.user_pins`, `zhihu.search.topics`, `zhihu.related.keywords`, `zhihu.list.user_questions`, `zhihu.list.user_columns`, `zhihu.list.user_collections`, `zhihu.list.collection_items`, `zhihu.search.columns`, `zhihu.list.question_comments`, `zhihu.list.article_comments`, `zhihu.get.ai_answer`, `zhihu.search.videos`, `zhihu.search.papers`, `zhihu.search.ebooks`, `zhihu.search.paid_stories`, `zhihu.related.articles`, `zhihu.list.user_included_articles`, `zhihu.list.home_posts`
- 竞品监控: `zhihu.get.article`, `zhihu.list.column_articles`, `zhihu.get.pin`, `zhihu.get.user`, `zhihu.search.users`, `zhihu.list.user_answers`, `zhihu.list.user_articles`, `zhihu.list.user_pins`, `zhihu.list.user_questions`, `zhihu.list.user_columns`
- 热点研究: `zhihu.list.trends`, `zhihu.search.topics`, `zhihu.related.keywords`, `zhihu.get.ai_answer`, `zhihu.list.search_discoveries`, `zhihu.list.home_posts`, `zhihu.list.hot_searches`
- 找博主: `zhihu.get.user`, `zhihu.search.users`, `zhihu.search.columns`, `zhihu.list.user_included_articles`
- 选品定价: `zhihu.search.ebooks`
