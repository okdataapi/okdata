# Douban Movie API

> Films and series as Chinese audiences rate them: titles, ratings, reviews, short comments and the hot lists.

Canonical page: https://okdata.online/apis/douban/

6 endpoints, $0.029 per call. Region: Mainland China. No Douban Movie login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Douban hot movies](https://okdata.online/apis/douban/movies/trending/) | `douban.movies.trending` | MediaTitle[] | $0.029 per call · about 20 results per page |
| [Douban hot TV series](https://okdata.online/apis/douban/tv/trending/) | `douban.tv.trending` | MediaTitle[] | $0.029 per call · about 20 results per page |
| [Douban title details](https://okdata.online/apis/douban/titles/get/) | `douban.titles.get` | MediaTitle | $0.029 per call |
| [Douban long reviews](https://okdata.online/apis/douban/titles/reviews/list/) | `douban.titles.reviews.list` | Review[] | $0.029 per call · about 20 reviews per page |
| [Douban review full text](https://okdata.online/apis/douban/reviews/get/) | `douban.reviews.get` | Review | $0.029 per call |
| [Douban short comments](https://okdata.online/apis/douban/titles/comments/list/) | `douban.titles.comments.list` | Review[] | $0.029 per call · about 20 reviews per page |

## Good for

- Trend research: `douban.movies.trending`, `douban.tv.trending`
- Content research: `douban.titles.get`
- Word of mouth: `douban.titles.reviews.list`, `douban.reviews.get`, `douban.titles.comments.list`
