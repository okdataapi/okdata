# Lemmy API

> The federated link aggregator, run on many servers: a community's posts, a server's front page, post search and the comments in a community, with upvotes, downvotes and net scores.

Canonical page: https://okdata.online/apis/lemmy/

4 endpoints, $0.0035 per call. Region: Global. No Lemmy login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Lemmy community posts](https://okdata.online/apis/lemmy/communities/posts/list/) | `lemmy.list.community_posts` | Post[] | $0.0035 per call · about 20 posts per page |
| [Lemmy front page](https://okdata.online/apis/lemmy/posts/list/) | `lemmy.list.feed_posts` | Post[] | $0.0035 per call · about 20 posts per page |
| [Lemmy post search](https://okdata.online/apis/lemmy/posts/search/) | `lemmy.search.posts` | Post[] | $0.0035 per call · about 20 posts per page |
| [Lemmy community comments](https://okdata.online/apis/lemmy/communities/comments/list/) | `lemmy.list.community_comments` | Comment[] | $0.0035 per call · about 10 comments per page |

## Good for

- Content research: `lemmy.list.community_posts`, `lemmy.list.feed_posts`, `lemmy.search.posts`
- Word of mouth: `lemmy.list.community_posts`, `lemmy.search.posts`, `lemmy.list.community_comments`
- Trend research: `lemmy.list.feed_posts`
