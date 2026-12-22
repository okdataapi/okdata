# Reddit API

> Posts, comments, communities, people and what is trending.

Canonical page: https://okdata.online/apis/reddit/

19 endpoints, $0.0025 to $0.005 per call. Region: Global. No Reddit login or cookies needed.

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
| [Reddit comment replies](https://okdata.online/apis/reddit/comments/replies/list/) | `reddit.list.comment_replies` | Comment[] | $0.0025 per call · about 10 comments per page |
| [Reddit News and Games feeds](https://okdata.online/apis/reddit/feeds/posts/list/) | `reddit.list.feed_posts` | Post[] | $0.0025 per call · about 25 posts per page |
| [Reddit community highlights](https://okdata.online/apis/reddit/subreddits/highlights/list/) | `reddit.list.subreddit_highlights` | Post[] | $0.0025 per call · about 4 posts per page |
| [Reddit Explore topics](https://okdata.online/apis/reddit/topics/list/) | `reddit.list.topics` | Topic[] | $0.0025 per call · about 26 results per page |
| [Reddit communities in a topic](https://okdata.online/apis/reddit/topics/subreddits/list/) | `reddit.list.topic_subreddits` | Account[] | $0.0025 per call · about 100 accounts per page |
| [Reddit search suggestions](https://okdata.online/apis/reddit/suggestions/list/) | `reddit.list.suggestions` | Trend[] | $0.0025 per call · about 5 board entries per page |

## Good for

- Word of mouth: `reddit.search.posts`, `reddit.list.post_comments`, `reddit.search.subreddit_posts`, `reddit.list.user_comments`, `reddit.list.comment_replies`
- Content research: `reddit.search.posts`, `reddit.get.post`, `reddit.list.subreddit_posts`, `reddit.get.subreddit`, `reddit.get.post_transcript`, `reddit.search.subreddit_posts`, `reddit.list.feed_posts`, `reddit.list.subreddit_highlights`
- Competitor monitoring: `reddit.get.post`, `reddit.list.subreddit_posts`, `reddit.get.subreddit`, `reddit.get.user`, `reddit.list.user_posts`, `reddit.list.subreddit_highlights`
- Trend research: `reddit.popular.posts.list`, `reddit.list.trends`, `reddit.list.feed_posts`, `reddit.list.topics`, `reddit.list.topic_subreddits`, `reddit.list.suggestions`
- Creator discovery: `reddit.get.user`, `reddit.list.user_subreddits`, `reddit.list.topic_subreddits`
- Transcripts: `reddit.get.post_transcript`
