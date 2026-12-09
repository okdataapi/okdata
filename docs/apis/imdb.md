# IMDb API

> Film and TV titles: ratings, credits, plot, box office, awards, the Top 250 and entertainment news.

Canonical page: https://okdata.online/apis/imdb/

18 endpoints, $0.015 per call. Region: Global. No IMDb login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [IMDb title details](https://okdata.online/apis/imdb/titles/get/) | `imdb.titles.get` | MediaTitle | $0.015 per call |
| [IMDb title basics](https://okdata.online/apis/imdb/titles/base/get/) | `imdb.titles.base.get` | MediaTitle | $0.015 per call |
| [IMDb extended details](https://okdata.online/apis/imdb/titles/extended/get/) | `imdb.titles.extended.get` | MediaTitle | $0.015 per call |
| [IMDb title overview](https://okdata.online/apis/imdb/titles/overview/get/) | `imdb.titles.overview.get` | MediaTitle | $0.015 per call |
| [IMDb top cast and crew](https://okdata.online/apis/imdb/titles/credits/get/) | `imdb.titles.credits.get` | MediaTitle | $0.015 per call |
| [IMDb plot](https://okdata.online/apis/imdb/titles/plot/get/) | `imdb.titles.plot.get` | MediaTitle | $0.015 per call |
| [IMDb "Did you know"](https://okdata.online/apis/imdb/titles/trivia/get/) | `imdb.titles.trivia.get` | MediaTitle | $0.015 per call |
| [IMDb critic reviews summary](https://okdata.online/apis/imdb/titles/critics/get/) | `imdb.titles.critics.get` | MediaTitle | $0.015 per call |
| [IMDb awards summary](https://okdata.online/apis/imdb/titles/awards/get/) | `imdb.titles.awards.get` | MediaTitle | $0.015 per call |
| [IMDb user reviews summary](https://okdata.online/apis/imdb/titles/user_reviews/get/) | `imdb.titles.user_reviews.get` | MediaTitle | $0.015 per call |
| [IMDb box office](https://okdata.online/apis/imdb/titles/box_office/get/) | `imdb.titles.box_office.get` | MediaTitle | $0.015 per call |
| [IMDb release expectation](https://okdata.online/apis/imdb/titles/release/get/) | `imdb.titles.release.get` | MediaTitle | $0.015 per call |
| [IMDb countries of origin](https://okdata.online/apis/imdb/titles/countries/get/) | `imdb.titles.countries.get` | MediaTitle | $0.015 per call |
| [IMDb contribution questions](https://okdata.online/apis/imdb/titles/contribution_questions/get/) | `imdb.titles.contribution_questions.get` | MediaTitle | $0.015 per call |
| [IMDb "More like this"](https://okdata.online/apis/imdb/titles/similar/list/) | `imdb.titles.similar.list` | MediaTitle[] | $0.015 per call · about 12 results per page |
| [IMDb Top 250](https://okdata.online/apis/imdb/charts/titles/list/) | `imdb.charts.titles.list` | MediaTitle[] | $0.015 per call · about 250 results per page |
| [IMDb streaming picks](https://okdata.online/apis/imdb/streaming/titles/list/) | `imdb.streaming.titles.list` | MediaTitle[] | $0.015 per call · about 20 results per page |
| [IMDb news](https://okdata.online/apis/imdb/news/list/) | `imdb.news.list` | Post[] | $0.015 per call · about 20 posts per page |

## Good for

- Content research: `imdb.titles.get`, `imdb.titles.base.get`, `imdb.titles.extended.get`, `imdb.titles.overview.get`, `imdb.titles.credits.get`, `imdb.titles.plot.get`, `imdb.titles.trivia.get`, `imdb.titles.critics.get`, `imdb.titles.awards.get`, `imdb.titles.user_reviews.get`, `imdb.titles.box_office.get`, `imdb.titles.release.get`, `imdb.titles.countries.get`, `imdb.titles.contribution_questions.get`, `imdb.titles.similar.list`
- Trend research: `imdb.charts.titles.list`, `imdb.streaming.titles.list`, `imdb.news.list`
