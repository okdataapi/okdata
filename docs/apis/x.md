# X (Twitter) API

> Posts, accounts, search and trends, and boards of the top accounts and the most viewed posts of the week.

Canonical page: https://okdata.online/apis/x/

22 endpoints, $0.00033 to $0.06 per call. Region: Global. No X (Twitter) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [X post detail](https://okdata.online/apis/x/posts/get/) | `x.get.post` | Post | $0.0025 per call |
| [X post search](https://okdata.online/apis/x/posts/search/) | `x.search.posts` | Post[] | $0.006 per call · about 20 posts per page |
| [X account profile](https://okdata.online/apis/x/users/get/) | `x.get.user` | Account | $0.0025 per account · at most $0.25 per call |
| [X account posts](https://okdata.online/apis/x/users/posts/list/) | `x.list.user_posts` | Post[] | $0.0025 per call · about 20 posts per page |
| [X post replies](https://okdata.online/apis/x/posts/replies/list/) | `x.list.post_replies` | Post[] | $0.0035 per call · about 35 posts per page |
| [X post quotes](https://okdata.online/apis/x/posts/quotes/list/) | `x.list.post_quotes` | Post[] | $0.00033 per post · at most $0.0066 per call |
| [X article](https://okdata.online/apis/x/posts/article/get/) | `x.get.post_article` | Post | $0.0025 per call |
| [X thread](https://okdata.online/apis/x/threads/posts/list/) | `x.list.thread_posts` | Post[] | $0.005 per call · about 100 posts per page |
| [X account search](https://okdata.online/apis/x/users/search/) | `x.search.users` | Account[] | $0.00044 per account · at most $0.0088 per call |
| [X account mentions](https://okdata.online/apis/x/users/mentions/list/) | `x.list.user_mentions` | Post[] | $0.00033 per post · at most $0.0066 per call |
| [X list posts](https://okdata.online/apis/x/lists/posts/list/) | `x.list.list_posts` | Post[] | $0.0035 per call · about 100 posts per page |
| [X community profile](https://okdata.online/apis/x/communities/get/) | `x.get.community` | Community | $0.0025 per call |
| [X community posts](https://okdata.online/apis/x/communities/posts/list/) | `x.list.community_posts` | Post[] | $0.00033 per post · at most $0.0066 per call |
| [X community search](https://okdata.online/apis/x/communities/search/) | `x.search.communities` | Community[] | $0.0025 per call · about 20 results per page |
| [X account reposts](https://okdata.online/apis/x/users/reposts/list/) | `x.list.user_reposts` | Post[] | $0.0025 per call · about 20 posts per page |
| [X account live status](https://okdata.online/apis/x/live/users/get/) | `x.get.user_live` | LiveRoom | $0.0025 per call |
| [X video transcript](https://okdata.online/apis/x/posts/transcript/get/) | `x.get.post_transcript` | Transcript | $0.06 per call |
| [X account media posts](https://okdata.online/apis/x/users/media/list/) | `x.users.media.list` | Post[] | $0.0035 per call · about 20 posts per page |
| [X account replies](https://okdata.online/apis/x/users/replies/list/) | `x.users.replies.list` | Post[] | $0.0035 per call · about 20 posts per page |
| [X list details](https://okdata.online/apis/x/lists/get/) | `x.get.list` | Community | $0.035 per call |
| [X top accounts board](https://okdata.online/apis/x/users/trending/) | `x.trending.users` | Account[] | $0.022 per call · about 20 accounts per page |
| [X most viewed posts of the week](https://okdata.online/apis/x/posts/trending/) | `x.trending.posts` | Post[] | $0.0035 per call · about 20 posts per page |

## Good for

- Competitor monitoring: `x.get.post`, `x.get.user`, `x.list.user_posts`, `x.search.users`, `x.list.user_mentions`, `x.list.list_posts`, `x.list.user_reposts`, `x.get.user_live`, `x.users.media.list`, `x.users.replies.list`, `x.get.list`
- Content research: `x.get.post`, `x.get.post_article`, `x.list.thread_posts`, `x.get.community`, `x.list.community_posts`, `x.search.communities`, `x.list.user_reposts`, `x.get.post_transcript`, `x.users.media.list`, `x.get.list`, `x.trending.posts`
- Word of mouth: `x.search.posts`, `x.list.post_replies`, `x.list.post_quotes`, `x.list.user_mentions`, `x.list.community_posts`, `x.users.replies.list`
- Trend research: `x.search.posts`, `x.trending.users`, `x.trending.posts`
- Creator discovery: `x.get.user`, `x.search.users`, `x.search.communities`, `x.trending.users`
- Transcripts: `x.get.post_transcript`
