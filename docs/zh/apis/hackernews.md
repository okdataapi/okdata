# Hacker News API

> Y Combinator 旗下的科技资讯社区：首页热门、Ask HN、Show HN、帖子搜索（带得分和评论数）和帖子的评论串。

网页版：https://okdata.online/zh/apis/hackernews/

5 个接口，每次 $0.009 到 $0.035。地区：海外。不需要Hacker News账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Hacker News 首页热门](https://okdata.online/zh/apis/hackernews/stories/trending/) | `hackernews.trending.stories` | Post[] | $0.012/次 · 每页约 30 条帖子 |
| [Hacker News Ask HN 帖子](https://okdata.online/zh/apis/hackernews/stories/ask/list/) | `hackernews.list.ask_stories` | Post[] | $0.009/次 · 每页约 20 条帖子 |
| [Hacker News Show HN 帖子](https://okdata.online/zh/apis/hackernews/stories/show/list/) | `hackernews.list.show_stories` | Post[] | $0.009/次 · 每页约 20 条帖子 |
| [Hacker News 帖子搜索](https://okdata.online/zh/apis/hackernews/stories/search/) | `hackernews.search.stories` | Post[] | $0.009/次 · 每页约 20 条帖子 |
| [Hacker News 帖子评论](https://okdata.online/zh/apis/hackernews/stories/comments/list/) | `hackernews.list.story_comments` | Comment[] | $0.035/次 · 每页约 100 条评论 |

## 适合做什么

- 热点研究: `hackernews.trending.stories`, `hackernews.list.ask_stories`, `hackernews.list.show_stories`
- 口碑分析: `hackernews.list.ask_stories`, `hackernews.search.stories`, `hackernews.list.story_comments`
- 竞品监控: `hackernews.list.show_stories`, `hackernews.search.stories`
