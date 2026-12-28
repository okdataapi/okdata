# MediaTitle

> A film, series or episode as a film database shows it: rating, year, genres, credits and plot.

Canonical page: https://okdata.online/docs/objects/media_title/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | The database's ID: the Douban subject ID, or the IMDb tt… ID. The other title endpoints take it. |
| `url` | string | The title's page. |
| `title` | string | Title, in the language asked for (Douban: Chinese). |
| `original_title` | string \| null | Title in its original language, where given. |
| `type` | string \| null | Kind of title in the database's words, lower snake case: movie, tv_series, tv_episode, short… |
| `year` | integer \| null | Release year (a series: the first year). |
| `rating` | number \| null | Average rating on the scale in rating_max; null when there are too few ratings. |
| `rating_max` | number \| null | Top of the rating scale (10 on both). |
| `rating_count` | integer \| null | How many people rated it. |
| `genres` | string[] \| null | Genres, in the database's words. |
| `countries` | string[] \| null | Countries of origin, in the database's words. |
| `runtime_minutes` | integer \| null | Running time in minutes. |
| `poster_url` | string \| null | Poster image. |
| `summary` | string \| null | Plot summary. |
| `directors` | string[] \| null | Directors, by credited name. |
| `cast` | string[] \| null | Leading cast, by credited name, in billing order. |
| `rank` | integer \| null | Place on the chart or board, from 1; null outside them. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a MediaTitle

- [Douban hot movies](https://okdata.online/apis/douban/movies/trending/) (`douban.movies.trending`): $0.035 per call · about 20 results per page
- [Douban hot TV series](https://okdata.online/apis/douban/tv/trending/) (`douban.tv.trending`): $0.035 per call · about 20 results per page
- [Douban title details](https://okdata.online/apis/douban/titles/get/) (`douban.titles.get`): $0.035 per call
- [IMDb title details](https://okdata.online/apis/imdb/titles/get/) (`imdb.titles.get`): $0.022 per call
- [IMDb title basics](https://okdata.online/apis/imdb/titles/base/get/) (`imdb.titles.base.get`): $0.022 per call
- [IMDb extended details](https://okdata.online/apis/imdb/titles/extended/get/) (`imdb.titles.extended.get`): $0.022 per call
- [IMDb title overview](https://okdata.online/apis/imdb/titles/overview/get/) (`imdb.titles.overview.get`): $0.022 per call
- [IMDb top cast and crew](https://okdata.online/apis/imdb/titles/credits/get/) (`imdb.titles.credits.get`): $0.022 per call
- [IMDb plot](https://okdata.online/apis/imdb/titles/plot/get/) (`imdb.titles.plot.get`): $0.022 per call
- [IMDb "Did you know"](https://okdata.online/apis/imdb/titles/trivia/get/) (`imdb.titles.trivia.get`): $0.022 per call
- [IMDb critic reviews summary](https://okdata.online/apis/imdb/titles/critics/get/) (`imdb.titles.critics.get`): $0.022 per call
- [IMDb awards summary](https://okdata.online/apis/imdb/titles/awards/get/) (`imdb.titles.awards.get`): $0.022 per call
- [IMDb user reviews summary](https://okdata.online/apis/imdb/titles/user_reviews/get/) (`imdb.titles.user_reviews.get`): $0.022 per call
- [IMDb box office](https://okdata.online/apis/imdb/titles/box_office/get/) (`imdb.titles.box_office.get`): $0.022 per call
- [IMDb release expectation](https://okdata.online/apis/imdb/titles/release/get/) (`imdb.titles.release.get`): $0.022 per call
- [IMDb countries of origin](https://okdata.online/apis/imdb/titles/countries/get/) (`imdb.titles.countries.get`): $0.022 per call
- [IMDb "More like this"](https://okdata.online/apis/imdb/titles/similar/list/) (`imdb.titles.similar.list`): $0.022 per call · about 12 results per page
- [IMDb Top 250](https://okdata.online/apis/imdb/charts/titles/list/) (`imdb.charts.titles.list`): $0.022 per call · about 250 results per page
- [IMDb streaming picks](https://okdata.online/apis/imdb/streaming/titles/list/) (`imdb.streaming.titles.list`): $0.022 per call · about 20 results per page
- [Hongguo series index](https://okdata.online/apis/hongguo/series/list/) (`hongguo.list.series`): $0.016 per call · about 500 results per page
- [Hongguo series by genre](https://okdata.online/apis/hongguo/categories/series/list/) (`hongguo.list.category_series`): $0.016 per call · about 24 results per page
- [Hongguo release calendar](https://okdata.online/apis/hongguo/releases/list/) (`hongguo.list.releases`): $0.016 per call · about 100 results per page
- [Hongguo related series](https://okdata.online/apis/hongguo/series/related/list/) (`hongguo.list.related_series`): $0.016 per call · about 16 results per page
- [Hongguo series seasons](https://okdata.online/apis/hongguo/series/seasons/list/) (`hongguo.list.series_seasons`): $0.06 per call · about 10 results per page
- [Hongguo series search](https://okdata.online/apis/hongguo/series/search/) (`hongguo.search.series`): $0.06 per call · about 10 results per page
- [Bangumi subject search](https://okdata.online/apis/bangumi/subjects/search/) (`bangumi.search.subjects`): $0.06 per call · about 20 results per page
- [Bangumi subject details](https://okdata.online/apis/bangumi/subjects/get/) (`bangumi.get.subject`): $0.035 per call
- [Douban official charts](https://okdata.online/apis/douban/charts/titles/list/) (`douban.list.chart_titles`): $0.016 per call · about 20 results per page
- [Maoyan films now showing](https://okdata.online/apis/maoyan/movies/showing/list/) (`maoyan.list.showing_movies`): $0.06 per call · about 86 results per page
- [Maoyan films coming soon](https://okdata.online/apis/maoyan/movies/upcoming/list/) (`maoyan.list.upcoming_movies`): $0.48 per call · about 128 results per page
- [Maoyan most anticipated films](https://okdata.online/apis/maoyan/movies/anticipated/list/) (`maoyan.list.anticipated_movies`): $0.035 per call · about 10 results per page
- [Maoyan title search](https://okdata.online/apis/maoyan/movies/search/) (`maoyan.search.movies`): $0.06 per call · about 20 results per page
- [Maoyan film details](https://okdata.online/apis/maoyan/movies/get/) (`maoyan.get.movie`): $0.035 per call
- [Bilibili anime or series](https://okdata.online/apis/bilibili/bangumi/get/) (`bilibili.get.bangumi`): $0.0025 per call
- [iQIYI International title search](https://okdata.online/apis/iqiyi/titles/search/) (`iqiyi.search.titles`): $0.0035 per call · about 10 results per page
- [Hongguo performer's series](https://okdata.online/apis/hongguo/performers/series/list/) (`hongguo.list.performer_series`): $0.016 per call · about 70 results per page
- [Bilibili anime schedule](https://okdata.online/apis/bilibili/bangumi/schedule/list/) (`bilibili.list.bangumi_schedule`): $0.095 per call · about 50 results per page
- [Bilibili Manga charts](https://okdata.online/apis/bilibili/manga/trending/) (`bilibili.trending.manga`): $0.095 per call · about 50 results per page
- [iQIYI hot lists](https://okdata.online/apis/iqiyi/titles/trending/) (`iqiyi.trending.titles`): $0.045 per call · about 20 results per page
- [Douban title search](https://okdata.online/apis/douban/titles/search/) (`douban.search.titles`): $0.0035 per call · about 20 results per page
- [Hongguo short-drama charts](https://okdata.online/apis/hongguo/series/trending/) (`hongguo.trending.series`): $0.016 per call · about 20 results per page
- [Hongguo series details](https://okdata.online/apis/hongguo/series/get/) (`hongguo.get.series`): $0.0035 per call
- [iQIYI catalog by category](https://okdata.online/apis/iqiyi/titles/list/) (`iqiyi.list.titles`): $0.095 per call · about 48 results per page
- [Fanqie Novel charts](https://okdata.online/apis/fanqie/books/trending/) (`fanqie.trending.books`): $0.06 per call · about 20 results per page
- [Fanqie novel details](https://okdata.online/apis/fanqie/books/get/) (`fanqie.get.book`): $0.035 per call
- [Bilibili anime and film library](https://okdata.online/apis/bilibili/bangumi/library/list/) (`bilibili.list.bangumi_library`): $0.045 per call · about 20 results per page
- [Bilibili anime and film charts](https://okdata.online/apis/bilibili/bangumi/ranking/list/) (`bilibili.list.bangumi_ranking`): $0.095 per call · about 100 results per page
