# Truth Social API

> The social network founded by Donald Trump: a post by link, prominent accounts' profiles, posts and replies, and the posts trending now.

Canonical page: https://okdata.online/apis/truthsocial/

5 endpoints, $0.0035 per call. Region: Global. No Truth Social login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Truth Social post](https://okdata.online/apis/truthsocial/posts/get/) | `truthsocial.get.post` | Post | $0.0035 per call |
| [Truth Social account](https://okdata.online/apis/truthsocial/users/get/) | `truthsocial.get.user` | Account | $0.0035 per call |
| [Truth Social account posts](https://okdata.online/apis/truthsocial/users/posts/list/) | `truthsocial.list.user_posts` | Post[] | $0.0035 per call · about 20 posts per page |
| [Truth Social account replies](https://okdata.online/apis/truthsocial/users/replies/list/) | `truthsocial.list.user_replies` | Post[] | $0.0035 per call · about 20 posts per page |
| [Truth Social trending posts](https://okdata.online/apis/truthsocial/posts/trending/) | `truthsocial.trending.posts` | Post[] | $0.0035 per call · about 20 posts per page |

## Good for

- Content research: `truthsocial.get.post`, `truthsocial.list.user_posts`, `truthsocial.list.user_replies`, `truthsocial.trending.posts`
- Competitor monitoring: `truthsocial.get.post`, `truthsocial.get.user`, `truthsocial.list.user_posts`, `truthsocial.list.user_replies`
- Creator discovery: `truthsocial.get.user`
- Trend research: `truthsocial.trending.posts`
