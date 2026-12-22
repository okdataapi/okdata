# Toutiao API

> China’s news-feed app: full article text, videos, comments and creator accounts.

Canonical page: https://okdata.online/apis/toutiao/

12 endpoints, $0.0025 to $0.06 per call. Region: Mainland China. No Toutiao login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Toutiao creator search on Xingtu](https://okdata.online/apis/toutiao/xingtu/creators/search/) | `toutiao.search.xingtu_creators` | Creator[] | $0.0035 per call · about 20 creators per page |
| [Toutiao article](https://okdata.online/apis/toutiao/articles/get/) | `toutiao.articles.get` | Post | $0.0025 per call |
| [Toutiao video](https://okdata.online/apis/toutiao/videos/get/) | `toutiao.videos.get` | Post | $0.0025 per call |
| [Toutiao comments](https://okdata.online/apis/toutiao/posts/comments/list/) | `toutiao.posts.comments.list` | Comment[] | $0.0025 per call · about 20 comments per page |
| [Toutiao account profile](https://okdata.online/apis/toutiao/users/get/) | `toutiao.users.get` | Account | $0.0025 per call |
| [Toutiao hot board](https://okdata.online/apis/toutiao/trends/list/) | `toutiao.trends.list` | Trend[] | $0.0025 per call · about 50 board entries per page |
| [Toutiao video transcript](https://okdata.online/apis/toutiao/videos/transcript/get/) | `toutiao.videos.transcript.get` | Transcript | $0.06 per call |
| [Toutiao comment replies](https://okdata.online/apis/toutiao/comments/replies/list/) | `toutiao.list.comment_replies` | Comment[] | $0.035 per call · about 20 comments per page |
| [Toutiao search](https://okdata.online/apis/toutiao/posts/search/) | `toutiao.search.posts` | Post[] | $0.022 per call · about 10 posts per page |
| [Toutiao account search](https://okdata.online/apis/toutiao/users/search/) | `toutiao.search.users` | Account[] | $0.022 per call · about 10 accounts per page |
| [Toutiao account posts](https://okdata.online/apis/toutiao/users/posts/list/) | `toutiao.list.user_posts` | Post[] | $0.0025 per call · about 20 posts per page |
| [Toutiao search inside an account](https://okdata.online/apis/toutiao/users/posts/search/) | `toutiao.search.user_posts` | Post[] | $0.0025 per call · about 20 posts per page |

## Good for

- Creator discovery: `toutiao.search.xingtu_creators`, `toutiao.users.get`, `toutiao.search.users`
- Content research: `toutiao.articles.get`, `toutiao.videos.get`, `toutiao.videos.transcript.get`, `toutiao.search.posts`, `toutiao.list.user_posts`, `toutiao.search.user_posts`
- Competitor monitoring: `toutiao.articles.get`, `toutiao.videos.get`, `toutiao.users.get`, `toutiao.search.users`, `toutiao.list.user_posts`, `toutiao.search.user_posts`
- Word of mouth: `toutiao.posts.comments.list`, `toutiao.list.comment_replies`, `toutiao.search.posts`
- Trend research: `toutiao.trends.list`, `toutiao.search.posts`
- Transcripts: `toutiao.videos.transcript.get`
