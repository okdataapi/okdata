# Threads API

> Top posts by keyword and the searches it suggests, single posts and whole threads, an account's latest and media posts, and the replies under a post.

Canonical page: https://okdata.online/apis/threads/

16 endpoints, $0.0025 to $0.005 per call. Region: Global. No Threads login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Threads post search](https://okdata.online/apis/threads/posts/search/) | `threads.search.posts` | Post[] | $0.005 per call · about 20 posts per page |
| [Threads post detail](https://okdata.online/apis/threads/posts/get/) | `threads.get.post` | Post | $0.005 per call |
| [Threads account posts](https://okdata.online/apis/threads/users/posts/list/) | `threads.list.user_posts` | Post[] | $0.005 per call · about 25 posts per page |
| [Threads post replies](https://okdata.online/apis/threads/posts/comments/list/) | `threads.posts.comments.list` | Comment[] | $0.005 per call · about 20 comments per page |
| [Threads profile](https://okdata.online/apis/threads/users/get/) | `threads.get.user` | Account | $0.005 per call |
| [Threads account search](https://okdata.online/apis/threads/users/search/) | `threads.search.users` | Account[] | $0.005 per call · about 20 accounts per page |
| [Threads trending now](https://okdata.online/apis/threads/trends/list/) | `threads.trends.list` | Trend[] | $0.0025 per call · about 15 board entries per page |
| [Threads topic posts](https://okdata.online/apis/threads/topics/posts/list/) | `threads.topics.posts.list` | Post[] | $0.0025 per call · about 10 posts per page |
| [Threads account engagement](https://okdata.online/apis/threads/users/metrics/) | `threads.metrics.user` | Account | $0.0025 per call |
| [Threads communities](https://okdata.online/apis/threads/communities/list/) | `threads.list.communities` | Account[] | $0.0025 per call · about 20 accounts per page |
| [Threads recommended posts](https://okdata.online/apis/threads/posts/recommended/list/) | `threads.list.recommended_posts` | Post[] | $0.0025 per call · about 10 posts per page |
| [Threads account reposts](https://okdata.online/apis/threads/users/reposts/list/) | `threads.list.user_reposts` | Post[] | $0.0025 per call · about 10 posts per page |
| [Threads account replies](https://okdata.online/apis/threads/users/replies/list/) | `threads.list.user_replies` | Post[] | $0.0025 per call · about 10 posts per page |
| [Threads account media posts](https://okdata.online/apis/threads/users/media/list/) | `threads.list.user_media` | Post[] | $0.0025 per call · about 10 posts per page |
| [Threads thread](https://okdata.online/apis/threads/threads/posts/list/) | `threads.list.thread_posts` | Post[] | $0.0025 per call · about 20 posts per page |
| [Threads search suggestions](https://okdata.online/apis/threads/suggestions/list/) | `threads.list.search_suggestions` | Trend[] | $0.0025 per call · about 10 board entries per page |

## Good for

- Content research: `threads.search.posts`, `threads.get.post`, `threads.list.user_posts`, `threads.topics.posts.list`, `threads.list.communities`, `threads.list.recommended_posts`, `threads.list.user_reposts`, `threads.list.user_replies`, `threads.list.user_media`, `threads.list.thread_posts`, `threads.list.search_suggestions`
- Trend research: `threads.search.posts`, `threads.trends.list`, `threads.topics.posts.list`, `threads.list.communities`, `threads.list.recommended_posts`, `threads.list.search_suggestions`
- Competitor monitoring: `threads.get.post`, `threads.list.user_posts`, `threads.get.user`, `threads.metrics.user`, `threads.list.user_reposts`, `threads.list.user_replies`, `threads.list.user_media`
- Word of mouth: `threads.posts.comments.list`
- Creator discovery: `threads.get.user`, `threads.search.users`, `threads.metrics.user`
