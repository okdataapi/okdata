# Mastodon API

> The federated microblog network: a server's public timeline, its trending posts and one account's posts, with likes, boosts, replies, language and hashtags. Follower and following lists are never given.

Canonical page: https://okdata.online/apis/mastodon/

3 endpoints, $0.0035 per call. Region: Global. No Mastodon login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Mastodon server timeline](https://okdata.online/apis/mastodon/timeline/list/) | `mastodon.list.timeline_posts` | Post[] | $0.0035 per call · about 20 posts per page |
| [Mastodon trending posts](https://okdata.online/apis/mastodon/posts/trending/) | `mastodon.trending.posts` | Post[] | $0.0035 per call · about 20 posts per page |
| [A Mastodon account's posts](https://okdata.online/apis/mastodon/users/posts/list/) | `mastodon.list.user_posts` | Post[] | $0.0035 per call · about 20 posts per page |

## Good for

- Content research: `mastodon.list.timeline_posts`, `mastodon.trending.posts`, `mastodon.list.user_posts`
- Trend research: `mastodon.list.timeline_posts`, `mastodon.trending.posts`
- Competitor monitoring: `mastodon.list.user_posts`
