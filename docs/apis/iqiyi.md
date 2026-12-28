# iQiyi API

> Chinese long-video platform: video search with heat, likes and comments, and the hot lists by category with each title's heat.

Canonical page: https://okdata.online/apis/iqiyi/

8 endpoints, $0.0035 to $0.095 per call. Region: Mainland China. No iQiyi login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [iQiyi video search](https://okdata.online/apis/iqiyi/videos/search/) | `iqiyi.videos.search` | Post[] | $0.0035 per call · about 20 videos per page |
| [iQIYI International title search](https://okdata.online/apis/iqiyi/titles/search/) | `iqiyi.search.titles` | MediaTitle[] | $0.0035 per call · about 10 results per page |
| [iQIYI video details](https://okdata.online/apis/iqiyi/videos/get/) | `iqiyi.get.video` | Post | $0.0035 per call |
| [iQIYI hot lists](https://okdata.online/apis/iqiyi/titles/trending/) | `iqiyi.trending.titles` | MediaTitle[] | $0.045 per call · about 20 results per page |
| [iQIYI trending searches](https://okdata.online/apis/iqiyi/trends/list/) | `iqiyi.list.trends` | Trend[] | $0.007 per call · about 20 board entries per page |
| [iQIYI search suggestions](https://okdata.online/apis/iqiyi/keywords/related/) | `iqiyi.related.keywords` | KeywordRelated[] | $0.007 per call · about 20 results per page |
| [iQIYI catalog by category](https://okdata.online/apis/iqiyi/titles/list/) | `iqiyi.list.titles` | MediaTitle[] | $0.095 per call · about 48 results per page |
| [iQIYI episodes of a show](https://okdata.online/apis/iqiyi/titles/episodes/list/) | `iqiyi.list.title_episodes` | Post[] | $0.0035 per call · about 50 posts per page |

## Good for

- Content research: `iqiyi.videos.search`, `iqiyi.search.titles`, `iqiyi.get.video`, `iqiyi.trending.titles`, `iqiyi.related.keywords`, `iqiyi.list.titles`, `iqiyi.list.title_episodes`
- Trend research: `iqiyi.trending.titles`, `iqiyi.list.trends`
- Competitor monitoring: `iqiyi.list.titles`
