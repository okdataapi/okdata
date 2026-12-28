# 红果短剧 API

> 字节跳动旗下的短剧 App：全站剧目清单、按题材列剧（带热度和评分）、预约上线日历、剧评和单集点赞评论数。

网页版：https://okdata.online/zh/apis/hongguo/

18 个接口，每次 $0.0035 到 $0.06。地区：中国大陆。不需要红果短剧账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [红果短剧全站剧目清单](https://okdata.online/zh/apis/hongguo/series/list/) | `hongguo.list.series` | MediaTitle[] | $0.016/次 · 每页约 500 条结果 |
| [红果短剧按题材列剧](https://okdata.online/zh/apis/hongguo/categories/series/list/) | `hongguo.list.category_series` | MediaTitle[] | $0.016/次 · 每页约 24 条结果 |
| [红果短剧上线日历](https://okdata.online/zh/apis/hongguo/releases/list/) | `hongguo.list.releases` | MediaTitle[] | $0.016/次 · 每页约 100 条结果 |
| [红果短剧剧评](https://okdata.online/zh/apis/hongguo/series/reviews/list/) | `hongguo.list.series_reviews` | Review[] | $0.016/次 · 每页约 20 条评价 |
| [红果短剧单集点赞评论数](https://okdata.online/zh/apis/hongguo/episodes/metrics/) | `hongguo.metrics.episode` | Post | $0.0035/次 |
| [红果短剧单集评论](https://okdata.online/zh/apis/hongguo/episodes/comments/list/) | `hongguo.list.episode_comments` | Comment[] | $0.016/次 · 每页约 20 条评论 |
| [红果短剧相关推荐](https://okdata.online/zh/apis/hongguo/series/related/list/) | `hongguo.list.related_series` | MediaTitle[] | $0.016/次 · 每页约 16 条结果 |
| [红果短剧全部季](https://okdata.online/zh/apis/hongguo/series/seasons/list/) | `hongguo.list.series_seasons` | MediaTitle[] | $0.06/次 · 每页约 10 条结果 |
| [红果短剧搜索](https://okdata.online/zh/apis/hongguo/series/search/) | `hongguo.search.series` | MediaTitle[] | $0.06/次 · 每页约 10 条结果 |
| [红果社区推荐](https://okdata.online/zh/apis/hongguo/community/posts/list/) | `hongguo.list.community_posts` | Post[] | $0.06/次 · 每页约 10 条帖子 |
| [红果社区帖子详情](https://okdata.online/zh/apis/hongguo/community/posts/get/) | `hongguo.get.community_post` | Post | $0.035/次 |
| [红果社区帖子评论](https://okdata.online/zh/apis/hongguo/community/posts/comments/list/) | `hongguo.list.community_post_comments` | Comment[] | $0.035/次 · 每页约 10 条评论 |
| [红果社区评论回复](https://okdata.online/zh/apis/hongguo/community/comments/replies/list/) | `hongguo.list.community_comment_replies` | Comment[] | $0.035/次 · 每页约 10 条评论 |
| [红果短剧评论回复](https://okdata.online/zh/apis/hongguo/comments/replies/list/) | `hongguo.list.comment_replies` | Comment[] | $0.016/次 · 每页约 20 条评论 |
| [红果短剧演员作品](https://okdata.online/zh/apis/hongguo/performers/series/list/) | `hongguo.list.performer_series` | MediaTitle[] | $0.016/次 · 每页约 70 条结果 |
| [红果短剧榜单](https://okdata.online/zh/apis/hongguo/series/trending/) | `hongguo.trending.series` | MediaTitle[] | $0.016/次 · 每页约 20 条结果 |
| [红果短剧详情](https://okdata.online/zh/apis/hongguo/series/get/) | `hongguo.get.series` | MediaTitle | $0.0035/次 |
| [红果短剧搜索联想词](https://okdata.online/zh/apis/hongguo/keywords/related/) | `hongguo.related.keywords` | KeywordRelated[] | $0.0035/次 · 每页约 10 条结果 |

## 适合做什么

- 内容调研: `hongguo.list.series`, `hongguo.list.category_series`, `hongguo.metrics.episode`, `hongguo.list.episode_comments`, `hongguo.list.related_series`, `hongguo.list.series_seasons`, `hongguo.search.series`, `hongguo.list.community_posts`, `hongguo.get.community_post`, `hongguo.list.performer_series`, `hongguo.get.series`, `hongguo.related.keywords`
- 热点研究: `hongguo.list.category_series`, `hongguo.list.releases`, `hongguo.list.community_posts`, `hongguo.trending.series`, `hongguo.related.keywords`
- 口碑分析: `hongguo.list.series_reviews`, `hongguo.list.episode_comments`, `hongguo.list.community_post_comments`, `hongguo.list.community_comment_replies`, `hongguo.list.comment_replies`
- 竞品监控: `hongguo.metrics.episode`, `hongguo.list.related_series`, `hongguo.list.series_seasons`, `hongguo.search.series`, `hongguo.trending.series`, `hongguo.get.series`
