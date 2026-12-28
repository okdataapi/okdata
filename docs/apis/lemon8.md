# Lemon8 API

> The lifestyle app from TikTok's maker: post search, posts with views and saves, comments, accounts and hot searches.

Canonical page: https://okdata.online/apis/lemon8/

6 endpoints, $0.0025 to $0.005 per call. Region: Global. No Lemon8 login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Lemon8 post search](https://okdata.online/apis/lemon8/posts/search/) | `lemon8.posts.search` | Post[] | $0.0025 per call · about 8 posts per page |
| [Lemon8 post detail](https://okdata.online/apis/lemon8/posts/get/) | `lemon8.posts.get` | Post | $0.0025 per call |
| [Lemon8 post comments](https://okdata.online/apis/lemon8/posts/comments/list/) | `lemon8.posts.comments.list` | Comment[] | $0.005 per call · about 20 comments per page |
| [Lemon8 hot searches](https://okdata.online/apis/lemon8/trends/list/) | `lemon8.trends.list` | Trend[] | $0.0025 per call · about 10 board entries per page |
| [Lemon8 topic](https://okdata.online/apis/lemon8/topics/get/) | `lemon8.topics.get` | Topic | $0.0025 per call |
| [Lemon8 account](https://okdata.online/apis/lemon8/users/get/) | `lemon8.get.user` | Account | $0.0025 per call |

## Good for

- Content research: `lemon8.posts.search`, `lemon8.posts.get`
- Trend research: `lemon8.posts.search`, `lemon8.trends.list`, `lemon8.topics.get`
- Competitor monitoring: `lemon8.posts.get`
- Word of mouth: `lemon8.posts.comments.list`
- Creator discovery: `lemon8.get.user`
