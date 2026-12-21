# Lobsters API

> 邀请制的技术链接分享社区：最近有新评论的帖子、链接到某个网站的帖子和全部标签，带得票、评论数和标签。

网页版：https://okdata.online/zh/apis/lobsters/

8 个接口，每次 $0.0025 到 $0.06。地区：海外。不需要Lobsters账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Lobsters 最新讨论](https://okdata.online/zh/apis/lobsters/stories/active/list/) | `lobsters.list.active_stories` | Post[] | $0.06/次 · 每页约 25 条帖子 |
| [Lobsters 上链接到某网站的帖子](https://okdata.online/zh/apis/lobsters/domains/stories/list/) | `lobsters.list.domain_stories` | Post[] | $0.06/次 · 每页约 25 条帖子 |
| [Lobsters 标签](https://okdata.online/zh/apis/lobsters/tags/list/) | `lobsters.list.tags` | Topic[] | $0.007/次 · 每页约 120 条结果 |
| [Lobsters 首页热门](https://okdata.online/zh/apis/lobsters/stories/trending/) | `lobsters.trending.stories` | Post[] | $0.0025/次 · 每页约 25 条帖子 |
| [Lobsters 最新帖子](https://okdata.online/zh/apis/lobsters/stories/newest/list/) | `lobsters.list.newest_stories` | Post[] | $0.0025/次 · 每页约 25 条帖子 |
| [Lobsters 标签下的帖子](https://okdata.online/zh/apis/lobsters/tags/stories/list/) | `lobsters.list.tag_stories` | Post[] | $0.0025/次 · 每页约 25 条帖子 |
| [Lobsters 帖子详情](https://okdata.online/zh/apis/lobsters/stories/get/) | `lobsters.get.story` | Post | $0.0025/次 |
| [Lobsters 帖子评论](https://okdata.online/zh/apis/lobsters/stories/comments/list/) | `lobsters.list.story_comments` | Comment[] | $0.0025/次 · 每页约 50 条评论 |

## 适合做什么

- 热点研究: `lobsters.list.active_stories`, `lobsters.trending.stories`, `lobsters.list.newest_stories`, `lobsters.list.tag_stories`
- 内容调研: `lobsters.list.active_stories`, `lobsters.list.tags`, `lobsters.trending.stories`, `lobsters.list.newest_stories`, `lobsters.list.tag_stories`, `lobsters.get.story`, `lobsters.list.story_comments`
- 口碑分析: `lobsters.list.domain_stories`, `lobsters.list.story_comments`
- 竞品监控: `lobsters.list.domain_stories`
