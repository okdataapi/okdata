# BoxOffice

> A film's box office on one day: the takings and their share, shows, seats filled and the total so far, from a day's chart or a film's run.

Canonical page: https://okdata.online/docs/objects/box_office/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `movie_id` | string | The film's ID on the platform; the film endpoints take it. |
| `title` | string | The film's title. |
| `date` | string | The day, YYYY-MM-DD in Beijing time. |
| `rank` | integer \| null | Place on that day's chart, from 1; null in a film's own day-by-day figures. |
| `box_office` | number \| null | That day's box office in currency units (yuan); today's is the takings so far. |
| `currency` | string \| null | ISO currency code. |
| `box_office_share` | number \| null | Share of that day's box office across all films, percent (28.8 means 28.8%). |
| `shows` | integer \| null | Shows that day. |
| `show_share` | number \| null | Share of all shows that day, percent. |
| `occupancy` | number \| null | Seats filled, percent. |
| `total_box_office` | number \| null | Box office since release, in currency units, rounded as the platform shows it. |
| `days_released` | integer \| null | Days since release; 1 is the release day. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a BoxOffice

- [Maoyan daily box office chart](https://okdata.online/apis/maoyan/box_office/daily/list/) (`maoyan.list.daily_box_office`): $0.24 per call · about 155 results per page
- [Maoyan real-time box office](https://okdata.online/apis/maoyan/box_office/realtime/list/) (`maoyan.list.realtime_box_office`): $0.15 per call · about 102 results per page
- [Maoyan box office of a film by day](https://okdata.online/apis/maoyan/box_office/movies/history/) (`maoyan.history.movie_box_office`): $0.06 per call · about 30 results per page
