# Reddit API

> Posts, comments, communities, people and what is trending.

Canonical page: https://okdata.online/apis/reddit/

13 endpoints, $0.0025 to $0.005 per call. Region: Global. No Reddit login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Reddit post search](https://okdata.online/apis/reddit/posts/search/) | `reddit.search.posts` | Post[] | $0.005 per call · about 25 posts per page |
| [Reddit post detail](https://okdata.online/apis/reddit/posts/get/) | `reddit.get.post` | Post | $0.0025 per call |
| [Reddit post comments](https://okdata.online/apis/reddit/posts/comments/list/) | `reddit.list.post_comments` | Comment[] | $0.0025 per call · about 10 comments per page |
| [Reddit Popular feed](https://okdata.online/apis/reddit/popular/posts/list/) | `reddit.popular.posts.list` | Post[] | $0.0025 per call · about 10 posts per page |
| [Reddit community posts](https://okdata.online/apis/reddit/subreddits/posts/list/) | `reddit.list.subreddit_posts` | Post[] | $0.005 per call · about 25 posts per page |
| [Reddit community profile](https://okdata.online/apis/reddit/subreddits/get/) | `reddit.get.subreddit` | Account | $0.0025 per call |
| [Reddit trending searches](https://okdata.online/apis/reddit/trends/list/) | `reddit.list.trends` | Trend[] | $0.0025 per call · about 6 board entries per page |
| [Reddit user profile](https://okdata.online/apis/reddit/users/get/) | `reddit.get.user` | Account | $0.0025 per call |
| [Reddit user posts](https://okdata.online/apis/reddit/users/posts/list/) | `reddit.list.user_posts` | Post[] | $0.0025 per call · about 25 posts per page |
| [Reddit user active communities](https://okdata.online/apis/reddit/users/subreddits/list/) | `reddit.list.user_subreddits` | Account[] | $0.0025 per call · about 30 accounts per page |
| [Reddit video transcript](https://okdata.online/apis/reddit/posts/transcript/get/) | `reddit.get.post_transcript` | Transcript | $0.005 per call |
| [Reddit search inside a community](https://okdata.online/apis/reddit/subreddits/posts/search/) | `reddit.search.subreddit_posts` | Post[] | $0.005 per call · about 10 posts per page |
| [Reddit user comments](https://okdata.online/apis/reddit/users/comments/list/) | `reddit.list.user_comments` | Comment[] | $0.0025 per call · about 25 comments per page |

## Good for

- Word of mouth: `reddit.search.posts`, `reddit.list.post_comments`, `reddit.search.subreddit_posts`, `reddit.list.user_comments`
- Content research: `reddit.search.posts`, `reddit.get.post`, `reddit.list.subreddit_posts`, `reddit.get.subreddit`, `reddit.get.post_transcript`, `reddit.search.subreddit_posts`
- Competitor monitoring: `reddit.get.post`, `reddit.list.subreddit_posts`, `reddit.get.subreddit`, `reddit.get.user`, `reddit.list.user_posts`
- Trend research: `reddit.popular.posts.list`, `reddit.list.trends`
- Creator discovery: `reddit.get.user`, `reddit.list.user_subreddits`
- Transcripts: `reddit.get.post_transcript`
