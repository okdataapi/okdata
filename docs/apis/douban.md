# Douban Movie API

> Films and series as Chinese audiences rate them: titles, ratings, reviews, short comments and the hot lists.

Canonical page: https://okdata.online/apis/douban/

11 endpoints, $0.0025 to $0.06 per call. Region: Mainland China. No Douban Movie login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Douban hot movies](https://okdata.online/apis/douban/movies/trending/) | `douban.movies.trending` | MediaTitle[] | $0.035 per call · about 20 results per page |
| [Douban hot TV series](https://okdata.online/apis/douban/tv/trending/) | `douban.tv.trending` | MediaTitle[] | $0.035 per call · about 20 results per page |
| [Douban title details](https://okdata.online/apis/douban/titles/get/) | `douban.titles.get` | MediaTitle | $0.035 per call |
| [Douban long reviews](https://okdata.online/apis/douban/titles/reviews/list/) | `douban.titles.reviews.list` | Review[] | $0.035 per call · about 20 reviews per page |
| [Douban review full text](https://okdata.online/apis/douban/reviews/get/) | `douban.reviews.get` | Review | $0.035 per call |
| [Douban short comments](https://okdata.online/apis/douban/titles/comments/list/) | `douban.titles.comments.list` | Review[] | $0.035 per call · about 20 reviews per page |
| [Douban official charts](https://okdata.online/apis/douban/charts/titles/list/) | `douban.list.chart_titles` | MediaTitle[] | $0.016 per call · about 20 results per page |
| [Douban group profile](https://okdata.online/apis/douban/groups/get/) | `douban.get.group` | Community | $0.0025 per call |
| [Douban group topics](https://okdata.online/apis/douban/groups/topics/list/) | `douban.list.group_topics` | Post[] | $0.06 per call · about 20 posts per page |
| [Douban group topic](https://okdata.online/apis/douban/groups/topics/get/) | `douban.get.group_topic` | Post | $0.0035 per call |
| [Douban group topic replies](https://okdata.online/apis/douban/groups/topics/replies/list/) | `douban.list.topic_replies` | Comment[] | $0.0035 per call · about 100 comments per page |

## Good for

- Trend research: `douban.movies.trending`, `douban.tv.trending`, `douban.list.chart_titles`
- Content research: `douban.titles.get`, `douban.list.chart_titles`, `douban.get.group`, `douban.list.group_topics`, `douban.get.group_topic`
- Word of mouth: `douban.titles.reviews.list`, `douban.reviews.get`, `douban.titles.comments.list`, `douban.list.group_topics`, `douban.get.group_topic`, `douban.list.topic_replies`
- Competitor monitoring: `douban.get.group`
