# 豆瓣电影 API

> 中国观众怎么评价影视：条目、评分、影评、短评和近期热门。

网页版：https://okdata.online/zh/apis/douban/

6 个接口，每次 $0.029。地区：中国大陆。不需要豆瓣电影账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [豆瓣近期热门电影](https://okdata.online/zh/apis/douban/movies/trending/) | `douban.movies.trending` | MediaTitle[] | $0.029/次 · 每页约 20 条结果 |
| [豆瓣近期热门剧集](https://okdata.online/zh/apis/douban/tv/trending/) | `douban.tv.trending` | MediaTitle[] | $0.029/次 · 每页约 20 条结果 |
| [豆瓣条目详情](https://okdata.online/zh/apis/douban/titles/get/) | `douban.titles.get` | MediaTitle | $0.029/次 |
| [豆瓣影评](https://okdata.online/zh/apis/douban/titles/reviews/list/) | `douban.titles.reviews.list` | Review[] | $0.029/次 · 每页约 20 条评价 |
| [豆瓣影评全文](https://okdata.online/zh/apis/douban/reviews/get/) | `douban.reviews.get` | Review | $0.029/次 |
| [豆瓣短评](https://okdata.online/zh/apis/douban/titles/comments/list/) | `douban.titles.comments.list` | Review[] | $0.029/次 · 每页约 20 条评价 |

## 适合做什么

- 热点研究: `douban.movies.trending`, `douban.tv.trending`
- 内容调研: `douban.titles.get`
- 口碑分析: `douban.titles.reviews.list`, `douban.reviews.get`, `douban.titles.comments.list`
