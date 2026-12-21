# Baijiahao (百家号) API

> Baidu's publishing platform, whose posts show up across Baidu search: post search, videos, account search and account profiles.

Canonical page: https://okdata.online/apis/baijiahao/

4 endpoints, $0.028 per call. Region: Mainland China. No Baijiahao (百家号) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Baijiahao post search](https://okdata.online/apis/baijiahao/posts/search/) | `baijiahao.posts.search` | Post[] | $0.028 per call · about 10 posts per page |
| [Baijiahao video](https://okdata.online/apis/baijiahao/videos/get/) | `baijiahao.videos.get` | Post | $0.028 per call |
| [Baijiahao account search](https://okdata.online/apis/baijiahao/users/search/) | `baijiahao.users.search` | Account[] | $0.028 per call · about 10 accounts per page |
| [Baijiahao account](https://okdata.online/apis/baijiahao/users/get/) | `baijiahao.users.get` | Account | $0.028 per call |

## Good for

- Word of mouth: `baijiahao.posts.search`
- Content research: `baijiahao.posts.search`, `baijiahao.videos.get`
- Creator discovery: `baijiahao.users.search`, `baijiahao.users.get`
