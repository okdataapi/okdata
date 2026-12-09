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

- [Douban hot movies](https://okdata.online/apis/douban/movies/trending/) (`douban.movies.trending`): $0.029 per call · about 20 results per page
- [Douban hot TV series](https://okdata.online/apis/douban/tv/trending/) (`douban.tv.trending`): $0.029 per call · about 20 results per page
- [Douban title details](https://okdata.online/apis/douban/titles/get/) (`douban.titles.get`): $0.029 per call
- [IMDb title details](https://okdata.online/apis/imdb/titles/get/) (`imdb.titles.get`): $0.015 per call
- [IMDb title basics](https://okdata.online/apis/imdb/titles/base/get/) (`imdb.titles.base.get`): $0.015 per call
- [IMDb extended details](https://okdata.online/apis/imdb/titles/extended/get/) (`imdb.titles.extended.get`): $0.015 per call
- [IMDb title overview](https://okdata.online/apis/imdb/titles/overview/get/) (`imdb.titles.overview.get`): $0.015 per call
- [IMDb top cast and crew](https://okdata.online/apis/imdb/titles/credits/get/) (`imdb.titles.credits.get`): $0.015 per call
- [IMDb plot](https://okdata.online/apis/imdb/titles/plot/get/) (`imdb.titles.plot.get`): $0.015 per call
- [IMDb "Did you know"](https://okdata.online/apis/imdb/titles/trivia/get/) (`imdb.titles.trivia.get`): $0.015 per call
- [IMDb critic reviews summary](https://okdata.online/apis/imdb/titles/critics/get/) (`imdb.titles.critics.get`): $0.015 per call
- [IMDb awards summary](https://okdata.online/apis/imdb/titles/awards/get/) (`imdb.titles.awards.get`): $0.015 per call
- [IMDb user reviews summary](https://okdata.online/apis/imdb/titles/user_reviews/get/) (`imdb.titles.user_reviews.get`): $0.015 per call
- [IMDb box office](https://okdata.online/apis/imdb/titles/box_office/get/) (`imdb.titles.box_office.get`): $0.015 per call
- [IMDb release expectation](https://okdata.online/apis/imdb/titles/release/get/) (`imdb.titles.release.get`): $0.015 per call
- [IMDb countries of origin](https://okdata.online/apis/imdb/titles/countries/get/) (`imdb.titles.countries.get`): $0.015 per call
- [IMDb contribution questions](https://okdata.online/apis/imdb/titles/contribution_questions/get/) (`imdb.titles.contribution_questions.get`): $0.015 per call
- [IMDb "More like this"](https://okdata.online/apis/imdb/titles/similar/list/) (`imdb.titles.similar.list`): $0.015 per call · about 12 results per page
- [IMDb Top 250](https://okdata.online/apis/imdb/charts/titles/list/) (`imdb.charts.titles.list`): $0.015 per call · about 250 results per page
- [IMDb streaming picks](https://okdata.online/apis/imdb/streaming/titles/list/) (`imdb.streaming.titles.list`): $0.015 per call · about 20 results per page
