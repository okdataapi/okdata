# Nextdoor API

> 邻里社区网络，只到城市一级：某个城市的社区列表，以及它在 Nextdoor 上的概况（居民数、平均年龄和收入、自有住房比例、Nextdoor 的评分，本地商家、小组、二手帖和活动数量）。不提供居民个人的帖子和主页。

网页版：https://okdata.online/zh/apis/nextdoor/

2 个接口，每次 $0.0035。地区：海外。不需要Nextdoor账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Nextdoor 城市社区列表](https://okdata.online/zh/apis/nextdoor/neighborhoods/list/) | `nextdoor.list.neighborhoods` | Community[] | $0.0035/次 · 每页约 25 条结果 |
| [Nextdoor 城市概况](https://okdata.online/zh/apis/nextdoor/cities/get/) | `nextdoor.get.city` | Community | $0.0035/次 |

## 适合做什么

- 内容调研: `nextdoor.list.neighborhoods`, `nextdoor.get.city`
- 热点研究: `nextdoor.get.city`
