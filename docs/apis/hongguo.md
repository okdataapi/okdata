# Hongguo (Hongguo Short Drama) API

> ByteDance's short-drama app: every series it carries, series by genre with heat and ratings, upcoming releases by reservations, series reviews and episode likes and comments.

Canonical page: https://okdata.online/apis/hongguo/

18 endpoints, $0.0035 to $0.06 per call. Region: Mainland China. No Hongguo (Hongguo Short Drama) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Hongguo series index](https://okdata.online/apis/hongguo/series/list/) | `hongguo.list.series` | MediaTitle[] | $0.016 per call · about 500 results per page |
| [Hongguo series by genre](https://okdata.online/apis/hongguo/categories/series/list/) | `hongguo.list.category_series` | MediaTitle[] | $0.016 per call · about 24 results per page |
| [Hongguo release calendar](https://okdata.online/apis/hongguo/releases/list/) | `hongguo.list.releases` | MediaTitle[] | $0.016 per call · about 100 results per page |
| [Hongguo series reviews](https://okdata.online/apis/hongguo/series/reviews/list/) | `hongguo.list.series_reviews` | Review[] | $0.016 per call · about 20 reviews per page |
| [Hongguo episode likes and comments](https://okdata.online/apis/hongguo/episodes/metrics/) | `hongguo.metrics.episode` | Post | $0.0035 per call |
| [Hongguo episode comments](https://okdata.online/apis/hongguo/episodes/comments/list/) | `hongguo.list.episode_comments` | Comment[] | $0.016 per call · about 20 comments per page |
| [Hongguo related series](https://okdata.online/apis/hongguo/series/related/list/) | `hongguo.list.related_series` | MediaTitle[] | $0.016 per call · about 16 results per page |
| [Hongguo series seasons](https://okdata.online/apis/hongguo/series/seasons/list/) | `hongguo.list.series_seasons` | MediaTitle[] | $0.06 per call · about 10 results per page |
| [Hongguo series search](https://okdata.online/apis/hongguo/series/search/) | `hongguo.search.series` | MediaTitle[] | $0.06 per call · about 10 results per page |
| [Hongguo community feed](https://okdata.online/apis/hongguo/community/posts/list/) | `hongguo.list.community_posts` | Post[] | $0.06 per call · about 10 posts per page |
| [Hongguo community post](https://okdata.online/apis/hongguo/community/posts/get/) | `hongguo.get.community_post` | Post | $0.035 per call |
| [Hongguo community comments](https://okdata.online/apis/hongguo/community/posts/comments/list/) | `hongguo.list.community_post_comments` | Comment[] | $0.035 per call · about 10 comments per page |
| [Hongguo community comment replies](https://okdata.online/apis/hongguo/community/comments/replies/list/) | `hongguo.list.community_comment_replies` | Comment[] | $0.035 per call · about 10 comments per page |
| [Hongguo review and comment replies](https://okdata.online/apis/hongguo/comments/replies/list/) | `hongguo.list.comment_replies` | Comment[] | $0.016 per call · about 20 comments per page |
| [Hongguo performer's series](https://okdata.online/apis/hongguo/performers/series/list/) | `hongguo.list.performer_series` | MediaTitle[] | $0.016 per call · about 70 results per page |
| [Hongguo short-drama charts](https://okdata.online/apis/hongguo/series/trending/) | `hongguo.trending.series` | MediaTitle[] | $0.016 per call · about 20 results per page |
| [Hongguo series details](https://okdata.online/apis/hongguo/series/get/) | `hongguo.get.series` | MediaTitle | $0.0035 per call |
| [Hongguo search suggestions](https://okdata.online/apis/hongguo/keywords/related/) | `hongguo.related.keywords` | KeywordRelated[] | $0.0035 per call · about 10 results per page |

## Good for

- Content research: `hongguo.list.series`, `hongguo.list.category_series`, `hongguo.metrics.episode`, `hongguo.list.episode_comments`, `hongguo.list.related_series`, `hongguo.list.series_seasons`, `hongguo.search.series`, `hongguo.list.community_posts`, `hongguo.get.community_post`, `hongguo.list.performer_series`, `hongguo.get.series`, `hongguo.related.keywords`
- Trend research: `hongguo.list.category_series`, `hongguo.list.releases`, `hongguo.list.community_posts`, `hongguo.trending.series`, `hongguo.related.keywords`
- Word of mouth: `hongguo.list.series_reviews`, `hongguo.list.episode_comments`, `hongguo.list.community_post_comments`, `hongguo.list.community_comment_replies`, `hongguo.list.comment_replies`
- Competitor monitoring: `hongguo.metrics.episode`, `hongguo.list.related_series`, `hongguo.list.series_seasons`, `hongguo.search.series`, `hongguo.trending.series`, `hongguo.get.series`
