# iQiyi API

> Chinese long-video platform: video search with heat, likes and comments.

Canonical page: https://okdata.online/apis/iqiyi/

3 endpoints, $0.0035 per call. Region: Mainland China. No iQiyi login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [iQiyi video search](https://okdata.online/apis/iqiyi/videos/search/) | `iqiyi.videos.search` | Post[] | $0.0035 per call · about 20 videos per page |
| [iQIYI International title search](https://okdata.online/apis/iqiyi/titles/search/) | `iqiyi.search.titles` | MediaTitle[] | $0.0035 per call · about 10 results per page |
| [iQIYI video details](https://okdata.online/apis/iqiyi/videos/get/) | `iqiyi.get.video` | Post | $0.0035 per call |

## Good for

- Content research: `iqiyi.videos.search`, `iqiyi.search.titles`, `iqiyi.get.video`
