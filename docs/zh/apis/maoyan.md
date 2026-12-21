# 猫眼 API

> 国内电影票务平台：各城市正在热映和即将上映的影片、带评分和想看人数的影片详情、影院场次和票价，以及单日和实时票房。

网页版：https://okdata.online/zh/apis/maoyan/

16 个接口，每次 $0.007 到 $0.48。地区：中国大陆。不需要猫眼账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [猫眼城市列表](https://okdata.online/zh/apis/maoyan/cities/list/) | `maoyan.list.cities` | SearchFilter[] | $0.007/次 · 每页约 1174 条结果 |
| [猫眼正在热映](https://okdata.online/zh/apis/maoyan/movies/showing/list/) | `maoyan.list.showing_movies` | MediaTitle[] | $0.06/次 · 每页约 86 条结果 |
| [猫眼即将上映](https://okdata.online/zh/apis/maoyan/movies/upcoming/list/) | `maoyan.list.upcoming_movies` | MediaTitle[] | $0.48/次 · 每页约 128 条结果 |
| [猫眼最受期待榜](https://okdata.online/zh/apis/maoyan/movies/anticipated/list/) | `maoyan.list.anticipated_movies` | MediaTitle[] | $0.035/次 · 每页约 10 条结果 |
| [猫眼影视搜索](https://okdata.online/zh/apis/maoyan/movies/search/) | `maoyan.search.movies` | MediaTitle[] | $0.06/次 · 每页约 20 条结果 |
| [猫眼影片详情](https://okdata.online/zh/apis/maoyan/movies/get/) | `maoyan.get.movie` | MediaTitle | $0.035/次 |
| [猫眼影片短评](https://okdata.online/zh/apis/maoyan/movies/comments/list/) | `maoyan.list.movie_comments` | Review[] | $0.035/次 · 每页约 15 条评价 |
| [猫眼影片排片日期](https://okdata.online/zh/apis/maoyan/movies/dates/list/) | `maoyan.list.movie_show_dates` | SearchFilter[] | $0.007/次 · 每页约 14 条结果 |
| [猫眼影片的放映影院](https://okdata.online/zh/apis/maoyan/movies/cinemas/list/) | `maoyan.list.movie_cinemas` | Place[] | $0.06/次 · 每页约 100 条结果 |
| [猫眼影片影院筛选项](https://okdata.online/zh/apis/maoyan/movies/cinemas/filters/list/) | `maoyan.list.movie_cinema_filters` | SearchFilter[] | $0.007/次 · 每页约 566 条结果 |
| [猫眼城市影院列表](https://okdata.online/zh/apis/maoyan/cinemas/list/) | `maoyan.list.cinemas` | Place[] | $0.06/次 · 每页约 100 条结果 |
| [猫眼影院筛选项](https://okdata.online/zh/apis/maoyan/cinemas/filters/list/) | `maoyan.list.cinema_filters` | SearchFilter[] | $0.007/次 · 每页约 589 条结果 |
| [猫眼影院场次和票价](https://okdata.online/zh/apis/maoyan/cinemas/get/) | `maoyan.get.cinema` | Place | $0.035/次 |
| [猫眼单日票房榜](https://okdata.online/zh/apis/maoyan/box_office/daily/list/) | `maoyan.list.daily_box_office` | BoxOffice[] | $0.24/次 · 每页约 155 条结果 |
| [猫眼实时票房](https://okdata.online/zh/apis/maoyan/box_office/realtime/list/) | `maoyan.list.realtime_box_office` | BoxOffice[] | $0.15/次 · 每页约 102 条结果 |
| [猫眼影片逐日票房](https://okdata.online/zh/apis/maoyan/box_office/movies/history/) | `maoyan.history.movie_box_office` | BoxOffice[] | $0.06/次 · 每页约 30 条结果 |

## 适合做什么

- 热点研究: `maoyan.list.cities`, `maoyan.list.showing_movies`, `maoyan.list.upcoming_movies`, `maoyan.list.anticipated_movies`, `maoyan.list.daily_box_office`, `maoyan.list.realtime_box_office`, `maoyan.history.movie_box_office`
- 竞品监控: `maoyan.list.showing_movies`, `maoyan.list.upcoming_movies`, `maoyan.search.movies`, `maoyan.get.movie`, `maoyan.list.movie_comments`, `maoyan.list.movie_show_dates`, `maoyan.list.movie_cinemas`, `maoyan.list.movie_cinema_filters`, `maoyan.list.cinemas`, `maoyan.list.cinema_filters`, `maoyan.get.cinema`, `maoyan.list.daily_box_office`, `maoyan.list.realtime_box_office`, `maoyan.history.movie_box_office`
- 内容调研: `maoyan.search.movies`
- 口碑分析: `maoyan.get.movie`, `maoyan.list.movie_comments`
