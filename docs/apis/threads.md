# Threads API

> Top posts by keyword, single posts, an account's latest posts and the replies under a post.

Canonical page: https://okdata.online/apis/threads/

8 endpoints, $0.0013 to $0.004 per call. Region: Global. No Threads login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Threads post search](https://okdata.online/apis/threads/posts/search/) | `threads.posts.search` | Post[] | $0.004 per call · about 20 posts per page |
| [Threads post detail](https://okdata.online/apis/threads/posts/get/) | `threads.posts.get` | Post | $0.004 per call |
| [Threads account posts](https://okdata.online/apis/threads/users/posts/list/) | `threads.users.posts.list` | Post[] | $0.004 per call · about 25 posts per page |
| [Threads post replies](https://okdata.online/apis/threads/posts/comments/list/) | `threads.posts.comments.list` | Comment[] | $0.004 per call · about 20 comments per page |
| [Threads profile](https://okdata.online/apis/threads/users/get/) | `threads.users.get` | Account | $0.004 per call |
| [Threads account search](https://okdata.online/apis/threads/users/search/) | `threads.users.search` | Account[] | $0.004 per call · about 20 accounts per page |
| [Threads trending now](https://okdata.online/apis/threads/trends/list/) | `threads.trends.list` | Trend[] | $0.0013 per call · about 15 board entries per page |
| [Threads topic posts](https://okdata.online/apis/threads/topics/posts/list/) | `threads.topics.posts.list` | Post[] | $0.0013 per call · about 10 posts per page |

## Good for

- Content research: `threads.posts.search`, `threads.posts.get`, `threads.users.posts.list`, `threads.topics.posts.list`
- Trend research: `threads.posts.search`, `threads.trends.list`, `threads.topics.posts.list`
- Competitor monitoring: `threads.posts.get`, `threads.users.posts.list`, `threads.users.get`
- Word of mouth: `threads.posts.comments.list`
- Creator discovery: `threads.users.get`, `threads.users.search`
