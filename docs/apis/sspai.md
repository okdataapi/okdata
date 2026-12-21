# sspai (少数派) API

> Chinese tech and productivity magazine: the front-page picks and the articles under a tag, with likes and comments.

Canonical page: https://okdata.online/apis/sspai/

2 endpoints, $0.016 to $0.06 per call. Region: Mainland China. No sspai (少数派) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [sspai front-page articles](https://okdata.online/apis/sspai/home/posts/list/) | `sspai.list.home_posts` | Post[] | $0.016 per call · about 10 posts per page |
| [sspai tag articles](https://okdata.online/apis/sspai/tags/posts/list/) | `sspai.list.tag_posts` | Post[] | $0.06 per call · about 20 posts per page |

## Good for

- Content research: `sspai.list.home_posts`, `sspai.list.tag_posts`
- Trend research: `sspai.list.home_posts`
