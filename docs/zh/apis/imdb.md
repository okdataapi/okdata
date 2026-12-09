# IMDb API

> 影视条目：评分、演职员、剧情、票房、奖项、Top 250 榜单和娱乐新闻。

网页版：https://okdata.online/zh/apis/imdb/

18 个接口，每次 $0.015。地区：海外。不需要IMDb账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [IMDb 条目详情](https://okdata.online/zh/apis/imdb/titles/get/) | `imdb.titles.get` | MediaTitle | $0.015/次 |
| [IMDb 条目基本信息](https://okdata.online/zh/apis/imdb/titles/base/get/) | `imdb.titles.base.get` | MediaTitle | $0.015/次 |
| [IMDb 扩展详情](https://okdata.online/zh/apis/imdb/titles/extended/get/) | `imdb.titles.extended.get` | MediaTitle | $0.015/次 |
| [IMDb 条目概览](https://okdata.online/zh/apis/imdb/titles/overview/get/) | `imdb.titles.overview.get` | MediaTitle | $0.015/次 |
| [IMDb 主要演职员](https://okdata.online/zh/apis/imdb/titles/credits/get/) | `imdb.titles.credits.get` | MediaTitle | $0.015/次 |
| [IMDb 剧情](https://okdata.online/zh/apis/imdb/titles/plot/get/) | `imdb.titles.plot.get` | MediaTitle | $0.015/次 |
| [IMDb 「你知道吗」](https://okdata.online/zh/apis/imdb/titles/trivia/get/) | `imdb.titles.trivia.get` | MediaTitle | $0.015/次 |
| [IMDb 影评人评价摘要](https://okdata.online/zh/apis/imdb/titles/critics/get/) | `imdb.titles.critics.get` | MediaTitle | $0.015/次 |
| [IMDb 奖项摘要](https://okdata.online/zh/apis/imdb/titles/awards/get/) | `imdb.titles.awards.get` | MediaTitle | $0.015/次 |
| [IMDb 用户评论摘要](https://okdata.online/zh/apis/imdb/titles/user_reviews/get/) | `imdb.titles.user_reviews.get` | MediaTitle | $0.015/次 |
| [IMDb 票房](https://okdata.online/zh/apis/imdb/titles/box_office/get/) | `imdb.titles.box_office.get` | MediaTitle | $0.015/次 |
| [IMDb 上映预期](https://okdata.online/zh/apis/imdb/titles/release/get/) | `imdb.titles.release.get` | MediaTitle | $0.015/次 |
| [IMDb 出品国家](https://okdata.online/zh/apis/imdb/titles/countries/get/) | `imdb.titles.countries.get` | MediaTitle | $0.015/次 |
| [IMDb 待补充信息](https://okdata.online/zh/apis/imdb/titles/contribution_questions/get/) | `imdb.titles.contribution_questions.get` | MediaTitle | $0.015/次 |
| [IMDb 相似推荐](https://okdata.online/zh/apis/imdb/titles/similar/list/) | `imdb.titles.similar.list` | MediaTitle[] | $0.015/次 · 每页约 12 条结果 |
| [IMDb Top 250 榜单](https://okdata.online/zh/apis/imdb/charts/titles/list/) | `imdb.charts.titles.list` | MediaTitle[] | $0.015/次 · 每页约 250 条结果 |
| [IMDb 流媒体精选](https://okdata.online/zh/apis/imdb/streaming/titles/list/) | `imdb.streaming.titles.list` | MediaTitle[] | $0.015/次 · 每页约 20 条结果 |
| [IMDb 娱乐新闻](https://okdata.online/zh/apis/imdb/news/list/) | `imdb.news.list` | Post[] | $0.015/次 · 每页约 20 条帖子 |

## 适合做什么

- 内容调研: `imdb.titles.get`, `imdb.titles.base.get`, `imdb.titles.extended.get`, `imdb.titles.overview.get`, `imdb.titles.credits.get`, `imdb.titles.plot.get`, `imdb.titles.trivia.get`, `imdb.titles.critics.get`, `imdb.titles.awards.get`, `imdb.titles.user_reviews.get`, `imdb.titles.box_office.get`, `imdb.titles.release.get`, `imdb.titles.countries.get`, `imdb.titles.contribution_questions.get`, `imdb.titles.similar.list`
- 热点研究: `imdb.charts.titles.list`, `imdb.streaming.titles.list`, `imdb.news.list`
