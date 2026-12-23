# 豆瓣电影 API

> 中国观众怎么评价影视：条目、评分、影评、短评和近期热门。

网页版：https://okdata.online/zh/apis/douban/

11 个接口，每次 $0.0025 到 $0.06。地区：中国大陆。不需要豆瓣电影账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [豆瓣近期热门电影](https://okdata.online/zh/apis/douban/movies/trending/) | `douban.movies.trending` | MediaTitle[] | $0.035/次 · 每页约 20 条结果 |
| [豆瓣近期热门剧集](https://okdata.online/zh/apis/douban/tv/trending/) | `douban.tv.trending` | MediaTitle[] | $0.035/次 · 每页约 20 条结果 |
| [豆瓣条目详情](https://okdata.online/zh/apis/douban/titles/get/) | `douban.titles.get` | MediaTitle | $0.035/次 |
| [豆瓣影评](https://okdata.online/zh/apis/douban/titles/reviews/list/) | `douban.titles.reviews.list` | Review[] | $0.035/次 · 每页约 20 条评价 |
| [豆瓣影评全文](https://okdata.online/zh/apis/douban/reviews/get/) | `douban.reviews.get` | Review | $0.035/次 |
| [豆瓣短评](https://okdata.online/zh/apis/douban/titles/comments/list/) | `douban.titles.comments.list` | Review[] | $0.035/次 · 每页约 20 条评价 |
| [豆瓣官方榜单](https://okdata.online/zh/apis/douban/charts/titles/list/) | `douban.list.chart_titles` | MediaTitle[] | $0.016/次 · 每页约 20 条结果 |
| [豆瓣小组资料](https://okdata.online/zh/apis/douban/groups/get/) | `douban.get.group` | Community | $0.0025/次 |
| [豆瓣小组帖子](https://okdata.online/zh/apis/douban/groups/topics/list/) | `douban.list.group_topics` | Post[] | $0.06/次 · 每页约 20 条帖子 |
| [豆瓣小组帖子详情](https://okdata.online/zh/apis/douban/groups/topics/get/) | `douban.get.group_topic` | Post | $0.0035/次 |
| [豆瓣小组帖子回复](https://okdata.online/zh/apis/douban/groups/topics/replies/list/) | `douban.list.topic_replies` | Comment[] | $0.0035/次 · 每页约 100 条评论 |

## 适合做什么

- 热点研究: `douban.movies.trending`, `douban.tv.trending`, `douban.list.chart_titles`
- 内容调研: `douban.titles.get`, `douban.list.chart_titles`, `douban.get.group`, `douban.list.group_topics`, `douban.get.group_topic`
- 口碑分析: `douban.titles.reviews.list`, `douban.reviews.get`, `douban.titles.comments.list`, `douban.list.group_topics`, `douban.get.group_topic`, `douban.list.topic_replies`
- 竞品监控: `douban.get.group`
