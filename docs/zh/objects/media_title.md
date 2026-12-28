# MediaTitle

> 影视数据库里的一部电影、剧集或单集：评分、年份、类型、主创和简介。

网页版：https://okdata.online/zh/docs/objects/media_title/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 数据库里的 ID：豆瓣条目 ID，或 IMDb 的 tt 开头 ID。其他条目接口直接用它。 |
| `url` | string | 条目页面地址。 |
| `title` | string | 片名，按所选语言（豆瓣为中文）。 |
| `original_title` | string \| null | 原名（有的话）。 |
| `type` | string \| null | 条目类型，数据库原文转成小写下划线：movie、tv_series、tv_episode、short 等。 |
| `year` | integer \| null | 上映年份（剧集为首播年份）。 |
| `rating` | number \| null | 平均评分，满分见 rating_max；评分人数太少时为 null。 |
| `rating_max` | number \| null | 评分满分（两者都是 10）。 |
| `rating_count` | integer \| null | 评分人数。 |
| `genres` | string[] \| null | 类型，数据库原文。 |
| `countries` | string[] \| null | 制片国家/地区，数据库原文。 |
| `runtime_minutes` | integer \| null | 片长（分钟）。 |
| `poster_url` | string \| null | 海报图片。 |
| `summary` | string \| null | 剧情简介。 |
| `directors` | string[] \| null | 导演（署名）。 |
| `cast` | string[] \| null | 主演（署名），按演职员表顺序。 |
| `rank` | integer \| null | 在榜单上的名次，从 1 开始；不是榜单时为 null。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 MediaTitle 的接口

- [豆瓣近期热门电影](https://okdata.online/zh/apis/douban/movies/trending/) (`douban.movies.trending`): $0.035/次 · 每页约 20 条结果
- [豆瓣近期热门剧集](https://okdata.online/zh/apis/douban/tv/trending/) (`douban.tv.trending`): $0.035/次 · 每页约 20 条结果
- [豆瓣条目详情](https://okdata.online/zh/apis/douban/titles/get/) (`douban.titles.get`): $0.035/次
- [IMDb 条目详情](https://okdata.online/zh/apis/imdb/titles/get/) (`imdb.titles.get`): $0.022/次
- [IMDb 条目基本信息](https://okdata.online/zh/apis/imdb/titles/base/get/) (`imdb.titles.base.get`): $0.022/次
- [IMDb 扩展详情](https://okdata.online/zh/apis/imdb/titles/extended/get/) (`imdb.titles.extended.get`): $0.022/次
- [IMDb 条目概览](https://okdata.online/zh/apis/imdb/titles/overview/get/) (`imdb.titles.overview.get`): $0.022/次
- [IMDb 主要演职员](https://okdata.online/zh/apis/imdb/titles/credits/get/) (`imdb.titles.credits.get`): $0.022/次
- [IMDb 剧情](https://okdata.online/zh/apis/imdb/titles/plot/get/) (`imdb.titles.plot.get`): $0.022/次
- [IMDb 「你知道吗」](https://okdata.online/zh/apis/imdb/titles/trivia/get/) (`imdb.titles.trivia.get`): $0.022/次
- [IMDb 影评人评价摘要](https://okdata.online/zh/apis/imdb/titles/critics/get/) (`imdb.titles.critics.get`): $0.022/次
- [IMDb 奖项摘要](https://okdata.online/zh/apis/imdb/titles/awards/get/) (`imdb.titles.awards.get`): $0.022/次
- [IMDb 用户评论摘要](https://okdata.online/zh/apis/imdb/titles/user_reviews/get/) (`imdb.titles.user_reviews.get`): $0.022/次
- [IMDb 票房](https://okdata.online/zh/apis/imdb/titles/box_office/get/) (`imdb.titles.box_office.get`): $0.022/次
- [IMDb 上映预期](https://okdata.online/zh/apis/imdb/titles/release/get/) (`imdb.titles.release.get`): $0.022/次
- [IMDb 出品国家](https://okdata.online/zh/apis/imdb/titles/countries/get/) (`imdb.titles.countries.get`): $0.022/次
- [IMDb 相似推荐](https://okdata.online/zh/apis/imdb/titles/similar/list/) (`imdb.titles.similar.list`): $0.022/次 · 每页约 12 条结果
- [IMDb Top 250 榜单](https://okdata.online/zh/apis/imdb/charts/titles/list/) (`imdb.charts.titles.list`): $0.022/次 · 每页约 250 条结果
- [IMDb 流媒体精选](https://okdata.online/zh/apis/imdb/streaming/titles/list/) (`imdb.streaming.titles.list`): $0.022/次 · 每页约 20 条结果
- [红果短剧全站剧目清单](https://okdata.online/zh/apis/hongguo/series/list/) (`hongguo.list.series`): $0.016/次 · 每页约 500 条结果
- [红果短剧按题材列剧](https://okdata.online/zh/apis/hongguo/categories/series/list/) (`hongguo.list.category_series`): $0.016/次 · 每页约 24 条结果
- [红果短剧上线日历](https://okdata.online/zh/apis/hongguo/releases/list/) (`hongguo.list.releases`): $0.016/次 · 每页约 100 条结果
- [红果短剧相关推荐](https://okdata.online/zh/apis/hongguo/series/related/list/) (`hongguo.list.related_series`): $0.016/次 · 每页约 16 条结果
- [红果短剧全部季](https://okdata.online/zh/apis/hongguo/series/seasons/list/) (`hongguo.list.series_seasons`): $0.06/次 · 每页约 10 条结果
- [红果短剧搜索](https://okdata.online/zh/apis/hongguo/series/search/) (`hongguo.search.series`): $0.06/次 · 每页约 10 条结果
- [Bangumi 条目搜索](https://okdata.online/zh/apis/bangumi/subjects/search/) (`bangumi.search.subjects`): $0.06/次 · 每页约 20 条结果
- [Bangumi 条目详情](https://okdata.online/zh/apis/bangumi/subjects/get/) (`bangumi.get.subject`): $0.035/次
- [豆瓣官方榜单](https://okdata.online/zh/apis/douban/charts/titles/list/) (`douban.list.chart_titles`): $0.016/次 · 每页约 20 条结果
- [猫眼正在热映](https://okdata.online/zh/apis/maoyan/movies/showing/list/) (`maoyan.list.showing_movies`): $0.06/次 · 每页约 86 条结果
- [猫眼即将上映](https://okdata.online/zh/apis/maoyan/movies/upcoming/list/) (`maoyan.list.upcoming_movies`): $0.48/次 · 每页约 128 条结果
- [猫眼最受期待榜](https://okdata.online/zh/apis/maoyan/movies/anticipated/list/) (`maoyan.list.anticipated_movies`): $0.035/次 · 每页约 10 条结果
- [猫眼影视搜索](https://okdata.online/zh/apis/maoyan/movies/search/) (`maoyan.search.movies`): $0.06/次 · 每页约 20 条结果
- [猫眼影片详情](https://okdata.online/zh/apis/maoyan/movies/get/) (`maoyan.get.movie`): $0.035/次
- [B 站番剧和剧集详情](https://okdata.online/zh/apis/bilibili/bangumi/get/) (`bilibili.get.bangumi`): $0.0025/次
- [爱奇艺国际版片库搜索](https://okdata.online/zh/apis/iqiyi/titles/search/) (`iqiyi.search.titles`): $0.0035/次 · 每页约 10 条结果
- [红果短剧演员作品](https://okdata.online/zh/apis/hongguo/performers/series/list/) (`hongguo.list.performer_series`): $0.016/次 · 每页约 70 条结果
- [B 站番剧更新时间表](https://okdata.online/zh/apis/bilibili/bangumi/schedule/list/) (`bilibili.list.bangumi_schedule`): $0.095/次 · 每页约 50 条结果
- [B 站漫画榜](https://okdata.online/zh/apis/bilibili/manga/trending/) (`bilibili.trending.manga`): $0.095/次 · 每页约 50 条结果
- [爱奇艺分类热榜](https://okdata.online/zh/apis/iqiyi/titles/trending/) (`iqiyi.trending.titles`): $0.045/次 · 每页约 20 条结果
- [豆瓣条目搜索](https://okdata.online/zh/apis/douban/titles/search/) (`douban.search.titles`): $0.0035/次 · 每页约 20 条结果
- [红果短剧榜单](https://okdata.online/zh/apis/hongguo/series/trending/) (`hongguo.trending.series`): $0.016/次 · 每页约 20 条结果
- [红果短剧详情](https://okdata.online/zh/apis/hongguo/series/get/) (`hongguo.get.series`): $0.0035/次
- [爱奇艺片库筛选](https://okdata.online/zh/apis/iqiyi/titles/list/) (`iqiyi.list.titles`): $0.095/次 · 每页约 48 条结果
- [番茄小说榜单](https://okdata.online/zh/apis/fanqie/books/trending/) (`fanqie.trending.books`): $0.06/次 · 每页约 20 条结果
- [番茄小说详情](https://okdata.online/zh/apis/fanqie/books/get/) (`fanqie.get.book`): $0.035/次
- [B 站番剧影视片库](https://okdata.online/zh/apis/bilibili/bangumi/library/list/) (`bilibili.list.bangumi_library`): $0.045/次 · 每页约 20 条结果
- [B 站番剧影视热门榜](https://okdata.online/zh/apis/bilibili/bangumi/ranking/list/) (`bilibili.list.bangumi_ranking`): $0.095/次 · 每页约 100 条结果
