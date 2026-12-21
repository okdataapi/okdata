# Yiche (易车) API

> Car news and video site: articles and videos, account search and an account's posts.

Canonical page: https://okdata.online/apis/yiche/

5 endpoints, $0.028 to $0.15 per call. Region: Mainland China. No Yiche (易车) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Yiche article](https://okdata.online/apis/yiche/articles/get/) | `yiche.articles.get` | Post | $0.028 per call |
| [Yiche video](https://okdata.online/apis/yiche/videos/get/) | `yiche.videos.get` | Post | $0.028 per call |
| [Yiche post search](https://okdata.online/apis/yiche/posts/search/) | `yiche.posts.search` | Post[] | $0.15 per call · about 5 posts per page |
| [Yiche account search](https://okdata.online/apis/yiche/users/search/) | `yiche.users.search` | Account[] | $0.028 per call · about 20 accounts per page |
| [Yiche account's posts](https://okdata.online/apis/yiche/users/posts/list/) | `yiche.users.posts.list` | Post[] | $0.028 per call · about 10 posts per page |

## Good for

- Content research: `yiche.articles.get`, `yiche.videos.get`, `yiche.posts.search`
- Word of mouth: `yiche.posts.search`
- Competitor monitoring: `yiche.posts.search`, `yiche.users.posts.list`
- Creator discovery: `yiche.users.search`
