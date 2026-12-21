# Maoyan (猫眼) API

> China's film ticketing app: the films showing and coming in each city, film details with ratings and want-to-see counts, cinemas with showtimes and prices, and the daily and real-time box office.

Canonical page: https://okdata.online/apis/maoyan/

16 endpoints, $0.007 to $0.48 per call. Region: Mainland China. No Maoyan (猫眼) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Maoyan cities](https://okdata.online/apis/maoyan/cities/list/) | `maoyan.list.cities` | SearchFilter[] | $0.007 per call · about 1174 results per page |
| [Maoyan films now showing](https://okdata.online/apis/maoyan/movies/showing/list/) | `maoyan.list.showing_movies` | MediaTitle[] | $0.06 per call · about 86 results per page |
| [Maoyan films coming soon](https://okdata.online/apis/maoyan/movies/upcoming/list/) | `maoyan.list.upcoming_movies` | MediaTitle[] | $0.48 per call · about 128 results per page |
| [Maoyan most anticipated films](https://okdata.online/apis/maoyan/movies/anticipated/list/) | `maoyan.list.anticipated_movies` | MediaTitle[] | $0.035 per call · about 10 results per page |
| [Maoyan title search](https://okdata.online/apis/maoyan/movies/search/) | `maoyan.search.movies` | MediaTitle[] | $0.06 per call · about 20 results per page |
| [Maoyan film details](https://okdata.online/apis/maoyan/movies/get/) | `maoyan.get.movie` | MediaTitle | $0.035 per call |
| [Maoyan short reviews of a film](https://okdata.online/apis/maoyan/movies/comments/list/) | `maoyan.list.movie_comments` | Review[] | $0.035 per call · about 15 reviews per page |
| [Maoyan show dates of a film](https://okdata.online/apis/maoyan/movies/dates/list/) | `maoyan.list.movie_show_dates` | SearchFilter[] | $0.007 per call · about 14 results per page |
| [Maoyan cinemas showing a film](https://okdata.online/apis/maoyan/movies/cinemas/list/) | `maoyan.list.movie_cinemas` | Place[] | $0.06 per call · about 100 results per page |
| [Maoyan cinema filters for a film](https://okdata.online/apis/maoyan/movies/cinemas/filters/list/) | `maoyan.list.movie_cinema_filters` | SearchFilter[] | $0.007 per call · about 566 results per page |
| [Maoyan cinemas in a city](https://okdata.online/apis/maoyan/cinemas/list/) | `maoyan.list.cinemas` | Place[] | $0.06 per call · about 100 results per page |
| [Maoyan cinema filters](https://okdata.online/apis/maoyan/cinemas/filters/list/) | `maoyan.list.cinema_filters` | SearchFilter[] | $0.007 per call · about 589 results per page |
| [Maoyan cinema showtimes and prices](https://okdata.online/apis/maoyan/cinemas/get/) | `maoyan.get.cinema` | Place | $0.035 per call |
| [Maoyan daily box office chart](https://okdata.online/apis/maoyan/box_office/daily/list/) | `maoyan.list.daily_box_office` | BoxOffice[] | $0.24 per call · about 155 results per page |
| [Maoyan real-time box office](https://okdata.online/apis/maoyan/box_office/realtime/list/) | `maoyan.list.realtime_box_office` | BoxOffice[] | $0.15 per call · about 102 results per page |
| [Maoyan box office of a film by day](https://okdata.online/apis/maoyan/box_office/movies/history/) | `maoyan.history.movie_box_office` | BoxOffice[] | $0.06 per call · about 30 results per page |

## Good for

- Trend research: `maoyan.list.cities`, `maoyan.list.showing_movies`, `maoyan.list.upcoming_movies`, `maoyan.list.anticipated_movies`, `maoyan.list.daily_box_office`, `maoyan.list.realtime_box_office`, `maoyan.history.movie_box_office`
- Competitor monitoring: `maoyan.list.showing_movies`, `maoyan.list.upcoming_movies`, `maoyan.search.movies`, `maoyan.get.movie`, `maoyan.list.movie_comments`, `maoyan.list.movie_show_dates`, `maoyan.list.movie_cinemas`, `maoyan.list.movie_cinema_filters`, `maoyan.list.cinemas`, `maoyan.list.cinema_filters`, `maoyan.get.cinema`, `maoyan.list.daily_box_office`, `maoyan.list.realtime_box_office`, `maoyan.history.movie_box_office`
- Content research: `maoyan.search.movies`
- Word of mouth: `maoyan.get.movie`, `maoyan.list.movie_comments`
